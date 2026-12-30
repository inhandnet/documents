#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
标准型号列表（Standard Model List）自动同步脚本（AI 清洗识别 + 零幻觉护栏）。

流程：
  1. git diff 检测变更的 Datasheets md 文件（或 --md-path 指定文件）
  2. 从路径提取语言（zh/en）、产品目录名与子目录名（如 Rail/Road）
  3. 定位 WordPress 产品 ID（Poweris ext-mapping API → WP REST 搜索 + 子目录匹配 → LLM 审查）
  4. 切出订购/型号相关章节，调用 DeepSeek 进行「类型识别（成品型号表 vs 命名规则/配件）+ 结构化清洗」
  5. 代码层确定性护栏：结构校验 + 零幻觉原文型号子串回查 + 线上对比去重 + 行数骤降 >50% 熔断
  6. 调用 WP 端点 POST /wp-json/inhand-models/v1/sync 写入 _inhand_standard_models_json（失败自动重试 3 次）

用法：
  python sync_standard_models.py                              # 自动检测 git diff 变更并同步
  python sync_standard_models.py --dry-run                    # 干跑，只校验不写入线上
  python sync_standard_models.py --md-path docs/en/IR302/... --dry-run
  python sync_standard_models.py --md-path docs/en/IR302/... --force
"""

import argparse
import base64
import html as html_lib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# 本地配置加载（优先环境变量，其次同目录 config.json）
LOCAL_CONFIG = {}
_config_path = Path(__file__).resolve().parent / "config.json"
if _config_path.exists():
    try:
        LOCAL_CONFIG = json.loads(_config_path.read_text(encoding="utf-8"))
    except Exception:
        pass

DEFAULT_LLM_URL = "https://llm-tg3jkhnwwk1q7xif.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/chat/completions"
DEFAULT_LLM_MODEL = "deepseek-v4.1-flash"

LLM_API_URL = (
    os.environ.get("DOC_LLM_API_URL")
    or os.environ.get("LLM_API_URL")
    or LOCAL_CONFIG.get("llm", {}).get("api_url", "")
    or DEFAULT_LLM_URL
).strip()
LLM_API_KEY = (
    os.environ.get("DOC_LLM_API_KEY")
    or os.environ.get("LLM_API_KEY")
    or LOCAL_CONFIG.get("llm", {}).get("api_key", "")
).strip()
LLM_MODEL = (
    os.environ.get("DOC_LLM_MODEL")
    or os.environ.get("LLM_MODEL")
    or LOCAL_CONFIG.get("llm", {}).get("model", "")
    or DEFAULT_LLM_MODEL
).strip()

_sites_config = LOCAL_CONFIG.get("sites", {})
SITES = {
    "zh": {
        "wp_url": (
            os.environ.get("WP_ZH_URL", "")
            or _sites_config.get("zh", {}).get("wp_url", "")
            or "https://www.inhand.com.cn"
        ).rstrip("/"),
        "wp_user": (
            os.environ.get("WP_ZH_USER", "")
            or os.environ.get("WP_USER", "")
            or _sites_config.get("zh", {}).get("wp_user", "")
            or "admin"
        ).strip(),
        "wp_app_password": (
            os.environ.get("WP_ZH_APP_PASSWORD", "")
            or os.environ.get("WP_APP_PASSWORD", "")
            or _sites_config.get("zh", {}).get("wp_app_password", "")
        ).strip(),
    },
    "en": {
        "wp_url": (
            os.environ.get("WP_EN_URL", "")
            or _sites_config.get("en", {}).get("wp_url", "")
            or "https://www.inhand.com/en"
        ).rstrip("/"),
        "wp_user": (
            os.environ.get("WP_EN_USER", "")
            or os.environ.get("WP_USER", "")
            or _sites_config.get("en", {}).get("wp_user", "")
            or "admin"
        ).strip(),
        "wp_app_password": (
            os.environ.get("WP_EN_APP_PASSWORD", "")
            or os.environ.get("WP_APP_PASSWORD", "")
            or _sites_config.get("en", {}).get("wp_app_password", "")
        ).strip(),
    },
}

POWERIS_ZH_BASE = os.environ.get("POWERIS_ZH_BASE", "").rstrip("/")
POWERIS_ZH_KEY = os.environ.get("POWERIS_ZH_KEY", "").strip()
POWERIS_EN_BASE = os.environ.get("POWERIS_EN_BASE", "").rstrip("/")
POWERIS_EN_KEY = os.environ.get("POWERIS_EN_KEY", "").strip()

DATASHEET_DIRS = {"datasheets", "specifications", "specs", "规格书"}
META_KEY = "_inhand_standard_models_json"

# 常见订购/型号章节关键词
ORDERING_HEADING_KEYWORDS = (
    "standard model",
    "model list",
    "ordering guide",
    "ordering information",
    "ordering",
    "product model",
    "base model",
    "order code",
    "标准型号",
    "型号列表",
    "订购指南",
    "订购信息",
    "订购型号",
    "产品型号",
    "选型",
)


class GuardError(Exception):
    """护栏拦截异常（零幻觉回查失败 / 结构异常 / 熔断）。"""


def log(msg: str):
    print(f"[MODEL-SYNC] {msg}", flush=True)


def basic_auth(username: str, password: str) -> str:
    token = base64.b64encode(f"{username}:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


def decode_git_path(path: str) -> str:
    """解码 git 输出的八进制转义路径（如 \\351\\200\\236 → 通用）"""
    parts = re.split(r"(\\[0-9]{3})", path)
    result = []
    for part in parts:
        if part.startswith("\\") and len(part) == 4:
            result.append(bytes([int(part[1:], 8)]))
        else:
            result.append(part.encode("utf-8"))
    return b"".join(result).decode("utf-8")


def is_special_datasheet(file_path: str) -> bool:
    """判断路径是否位于 Datasheets/special/（含嵌套如 Datasheets/通用/special/）下。"""
    lower_parts = [seg.lower() for seg in str(file_path or "").replace("\\", "/").split("/") if seg]
    has_datasheet = any(seg in DATASHEET_DIRS or "datasheet" in seg for seg in lower_parts)
    return has_datasheet and ("special" in lower_parts)


def get_changed_datasheet_files() -> list:
    """从 git diff 获取变更的 Datasheets md 文件"""
    before = os.environ.get("GITHUB_EVENT_BEFORE", "").strip()
    after = os.environ.get("GITHUB_SHA", "HEAD").strip() or "HEAD"

    if before and set(before) != {"0"}:
        cmd = ["git", "diff", "--name-only", "--diff-filter=ACMRT", before, after]
    else:
        cmd = ["git", "diff", "--name-only", "--diff-filter=ACMRT", "HEAD~1", "HEAD"]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        all_files = [
            decode_git_path(f.strip().strip('"'))
            for f in result.stdout.strip().split("\n")
            if f.strip()
        ]
    except subprocess.CalledProcessError as e:
        if before and set(before) != {"0"}:
            log(f"git diff {before}..{after} 失败，回退到 HEAD~1..HEAD: {e}")
            result = subprocess.run(
                ["git", "diff", "--name-only", "--diff-filter=ACMRT", "HEAD~1", "HEAD"],
                capture_output=True, text=True, check=True,
            )
            all_files = [
                decode_git_path(f.strip().strip('"'))
                for f in result.stdout.strip().split("\n")
                if f.strip()
            ]
        else:
            raise RuntimeError(f"git diff 失败: {e}") from e

    datasheet_files = []
    for f in all_files:
        parts = f.replace("\\", "/").split("/")
        if len(parts) < 5:
            continue
        if parts[0] != "docs" or parts[1] not in ("zh", "en"):
            continue
        if is_special_datasheet(f):
            log(f"跳过 special 目录文件: {f}")
            continue
        if parts[3].lower() in DATASHEET_DIRS or "datasheet" in parts[3].lower():
            fname = parts[-1].lower()
            dir_segs = {seg.lower() for seg in parts[4:-1]}
            if fname.endswith(".md") and fname != "readme.md" and not (dir_segs & {"img", "imgs", "images"}):
                datasheet_files.append(f)
    return datasheet_files


def parse_path(file_path: str) -> dict:
    """从 md 路径提取站点语言、产品目录名和子目录名（兼容相对路径与绝对测试路径）。"""
    norm_path = file_path.replace("\\", "/")
    parts = norm_path.split("/")
    docs_idx = -1
    for idx, seg in enumerate(parts):
        if seg == "docs" and idx + 2 < len(parts) and parts[idx + 1] in ("zh", "en"):
            docs_idx = idx
            break
    if docs_idx < 0:
        return None

    rel_parts = parts[docs_idx:]
    if len(rel_parts) < 4:
        return None
    site = rel_parts[1]
    product = rel_parts[2]
    # rel_parts[3] 通常是 Datasheets；rel_parts[4] 若不是 .md 文件本身，则为子目录（如 Rail/Road/General/通用）
    subdir = ""
    if len(rel_parts) >= 6:
        subdir = rel_parts[4]
    elif len(rel_parts) == 5 and not rel_parts[4].lower().endswith(".md"):
        subdir = rel_parts[4]

    repo_rel_path = "/".join(rel_parts)
    return {
        "site": site,
        "product": product,
        "subdir": subdir,
        "path": file_path,
        "repo_path": repo_rel_path,
    }


def _llm_chat(messages: list, max_tokens: int = 4096, timeout: int = 90) -> str:
    if not LLM_API_URL or not LLM_API_KEY:
        raise RuntimeError("未配置 LLM_API_KEY / DOC_LLM_API_KEY")
    payload = {
        "model": LLM_MODEL,
        "temperature": 0.0,
        "enable_thinking": False,
        "max_tokens": max_tokens,
        "messages": messages,
    }
    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json",
    }
    r = requests.post(LLM_API_URL, json=payload, headers=headers, timeout=timeout)
    if r.status_code != 200:
        raise RuntimeError(f"LLM API 返回 HTTP {r.status_code}: {r.text[:300]}")
    data = r.json()
    return (data.get("choices") or [{}])[0].get("message", {}).get("content", "").strip()


def _parse_json_from_llm(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```$", "", text)
    m = re.search(r"\{[\s\S]*\}", text)
    if not m:
        raise ValueError(f"AI 未返回合法 JSON: {text[:200]}")
    return json.loads(m.group(0))


def find_product_via_poweris(dir_name: str, subdir: str = "", lang: str = "en") -> str:
    """优先通过 Poweris PLM ext-mapping API 查询文档目录对应的网站产品名。"""
    if lang == "zh":
        api_base, api_key = POWERIS_ZH_BASE, POWERIS_ZH_KEY
    else:
        api_base, api_key = POWERIS_EN_BASE, POWERIS_EN_KEY

    if not api_base or not api_key:
        return None

    try:
        r = requests.get(
            f"{api_base}/api/plm/product/series/ext-mapping/names",
            params={"platform": "website", "name": dir_name},
            headers={"x-api-key": api_key},
            timeout=10,
        )
        if r.status_code != 200:
            return None
        result = (r.json() or {}).get("result", [])
        if not result or not isinstance(result, list):
            return None
        if len(result) == 1:
            log(f"poweris 映射: {dir_name} → {result[0]}")
            return result[0]
        if subdir:
            sub_low = subdir.lower()
            for name in result:
                if sub_low in name.lower():
                    log(f"poweris 映射(子目录): {dir_name}/{subdir} → {name}")
                    return name
        log(f"poweris 返回多个映射但无法按 subdir={subdir!r} 唯一确定: {result}")
        return None
    except Exception as e:
        log(f"poweris API 异常: {e}")
        return None


def _wp_headers(site: str) -> dict:
    cfg = SITES[site]
    if not cfg["wp_app_password"]:
        raise RuntimeError(f"未配置 {site} 站点 WP Application Password")
    return {
        "Authorization": basic_auth(cfg["wp_user"], cfg["wp_app_password"]),
        "Accept": "application/json",
        "User-Agent": "InHand-ModelSync/1.0",
    }


_PRODUCT_CATALOG_CACHE = {}


def _get_all_wp_products(site: str) -> list:
    """拉取并缓存站点完整产品标题列表（仅查 id/title/slug/status，绝不走 WP 正文全文搜索）。"""
    if site in _PRODUCT_CATALOG_CACHE:
        return _PRODUCT_CATALOG_CACHE[site]
    wp_url = SITES[site]["wp_url"]
    headers = _wp_headers(site)
    items = []
    page = 1
    while True:
        r = requests.get(
            f"{wp_url}/wp-json/wp/v2/product",
            headers=headers,
            params={
                "per_page": 100,
                "page": page,
                "status": "publish,draft,private",
                "_fields": "id,title,slug,status",
            },
            timeout=30,
        )
        if r.status_code == 400 and page > 1:
            break
        if r.status_code != 200:
            raise RuntimeError(f"拉取 WP 产品列表失败 HTTP {r.status_code}: {r.text[:200]}")
        batch = r.json()
        if not batch:
            break
        for p in batch:
            raw_title = (p.get("title") or {}).get("rendered", "")
            items.append({
                "id": p["id"],
                "name": html_lib.unescape(raw_title).strip(),
                "slug": p.get("slug", ""),
                "status": p.get("status", ""),
            })
        total_pages = int(r.headers.get("X-WP-TotalPages", "1") or "1")
        if page >= total_pages:
            break
        page += 1
    _PRODUCT_CATALOG_CACHE[site] = items
    log(f"已缓存 {site} 站点产品列表: 共 {len(items)} 个产品")
    return items


def _wp_search_products(keyword: str, site: str) -> list:
    """仅在已缓存的 WP 产品列表标题/Slug 中检索（彻底告别 WP 正文全文搜索误命中）。"""
    kw_norm = _norm_prod(keyword)
    if not kw_norm:
        return []
    catalog = _get_all_wp_products(site)
    hits = []
    for p in catalog:
        c_name = _norm_prod(p["name"])
        c_slug = _norm_prod(p["slug"])
        if kw_norm == c_name or kw_norm == c_slug or kw_norm in c_name or kw_norm in c_slug:
            hits.append(p)
    return hits


def ai_review_product_match(product_name: str, subdir: str, candidates: list, md_content: str = "") -> dict:
    """当 WP 搜索返回多个候选且无唯一精确匹配时，用 LLM 精准选择正确产品 ID。"""
    if not LLM_API_KEY:
        return None
    cand_lines = [f"ID={c['id']} | name={c['name']} | slug={c['slug']}" for c in candidates]
    hint = md_content[:800] if md_content else ""
    prompt = (
        f"规格书路径产品名: {product_name}\n"
        f"子目录名: {subdir or '(无)'}\n"
        f"官网候选产品列表:\n" + "\n".join(cand_lines) + "\n\n"
        f"文档开头节选:\n{hint}\n\n"
        "请判断这篇规格书唯一对应哪个官网产品。严禁把不同子系列（如 Rail vs Road、Lite vs 标准版）混配。"
        '仅返回严格 JSON: {"id": 数字ID(无匹配填0), "reason": "简短原因"}'
    )
    try:
        raw = _llm_chat([{"role": "user", "content": prompt}], max_tokens=200, timeout=30)
        obj = _parse_json_from_llm(raw)
        sel_id = int(obj.get("id", 0))
        if sel_id <= 0:
            log(f"AI 产品匹配判无匹配: {obj.get('reason', '')}")
            return None
        for c in candidates:
            if c["id"] == sel_id:
                log(f"AI 产品匹配选中: {c['name']} (ID={sel_id}) - {obj.get('reason', '')}")
                return c
        return None
    except Exception as e:
        log(f"AI 产品匹配异常: {e}")
        return None


def _norm_prod(s: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", (s or "").lower())


def _is_candidate_relevant(product_name: str, cand: dict) -> bool:
    """硬相关性过滤：防止 WP 全文搜索把正文里顺带提及该型号的无关产品（如 ER805 → 小星云管家）混入候选池。"""
    p_norm = _norm_prod(product_name)
    c_name = _norm_prod(cand.get("name", ""))
    c_slug = _norm_prod(cand.get("slug", ""))
    if not p_norm:
        return False
    # 1. 整体包含
    if p_norm in c_name or p_norm in c_slug or c_name in p_norm:
        return True
    # 2. 提取核心型号主干（例如 "InBOX710 人脸识别安卓工控机" → "inbox710"；"ISM8028U-S" → "ism8028u"）
    m_code = re.search(r"[a-z]{1,6}\d{2,5}[a-z]?", product_name, flags=re.IGNORECASE)
    if m_code:
        core = m_code.group(0).lower()
        if core in c_name or core in c_slug:
            return True
    return False


def _pick_more_specific_subproduct(base_name: str, candidates: list, file_path: str, md_content: str = ""):
    """同目录多子产品消歧（如 VG710 目录下的 VG710-H_Datasheet.md → VG710-H）。

    仅当文件名本身以完整词边界明确包含某个子产品名时才命中，绝不依赖正文提及，
    避免不同型号（如 CR202 vs CR202-Lite）因正文提及而串页。
    """
    fname = os.path.basename(file_path or "")
    if not fname:
        return None
    base_norm = _norm_prod(base_name)
    specifics = [
        c for c in candidates
        if c.get("status") == "publish"
        and _norm_prod(c["name"]).startswith(base_norm)
        and _norm_prod(c["name"]) != base_norm
    ]
    if not specifics:
        return None

    matched = []
    for c in specifics:
        cname = c["name"].strip()
        pat = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(cname) + r"(?![A-Za-z0-9-])", flags=re.IGNORECASE)
        if pat.search(fname):
            matched.append(c)

    if len(matched) == 1:
        log(f"按文件名子型号精确命中: {base_name} → {matched[0]['name']} (ID={matched[0]['id']})")
        return matched[0]
    return None


def resolve_explicit_product_mapping(product_name: str, subdir: str = "", file_path: str = "") -> str:
    """显式目录/子目录/文件名到官网产品名映射（优先于 Poweris 粗粒度系列映射）。

    解决同一产品目录下存在多个独立官网子产品页的场景（如 VG710 / VG710-H / VG710-M）。
    """
    p_low = (product_name or "").strip().lower()
    sub_low = (subdir or "").strip().lower()
    fname_low = os.path.basename(file_path or "").lower()

    if p_low == "vg710":
        if sub_low in ("5g版", "5g version") or "vg710-5g" in fname_low or "vg710_5g" in fname_low:
            return "VG710-H"
        if "m12" in fname_low or "vg710-m" in fname_low or "vg710_m" in fname_low:
            return "VG710-M"
        if sub_low in ("4g版", "4g version") or "vg710-4g" in fname_low or "vg710_4g" in fname_low:
            return "VG710"

    return None


def find_product_by_name(
    product_name: str, site: str, md_content: str = "", subdir: str = "", file_path: str = ""
) -> dict:
    """定位官网产品：仅允许显式路径映射 / 精确匹配 / Poweris 明确映射，禁用模糊/AI 选品。"""
    explicit_name = resolve_explicit_product_mapping(product_name, subdir=subdir, file_path=file_path)
    if explicit_name:
        log(f"显式子型号映射: {product_name}/{subdir or '-'} → {explicit_name}")
        prods = _wp_search_products(explicit_name, site)
        q_norm = _norm_prod(explicit_name)
        exact = [p for p in prods if _norm_prod(p["name"]) == q_norm or _norm_prod(p["slug"]) == q_norm]
        if len(exact) == 1:
            return exact[0]
        pub_exact = [p for p in exact if p.get("status") == "publish"]
        if len(pub_exact) == 1:
            return pub_exact[0]
        log(f"跳过: 显式映射目标 '{explicit_name}' 在 WP 无唯一精确匹配")
        return None

    website_name = find_product_via_poweris(product_name, subdir=subdir, lang=site)
    query_names = []
    if website_name:
        query_names.append((website_name, True))
    if subdir and subdir.lower() not in ("general", "通用", "specifications", "specs", "special"):
        query_names.append((f"{product_name}-{subdir}", False))
    query_names.append((product_name, False))
    # 中文交换机目录常见 -S 后缀（如 ISM8028U-S → ISM8028U），仅限中文站 IS* 交换机精确回退
    if site == "zh" and re.match(r"^IS[A-Z]\d", product_name, flags=re.IGNORECASE) and product_name.upper().endswith("-S"):
        query_names.append((product_name[:-2], False))

    seen_q = set()
    all_candidates = {}
    for q, from_poweris in query_names:
        if q in seen_q:
            continue
        seen_q.add(q)
        prods = _wp_search_products(q, site)

        filtered = prods if from_poweris else [p for p in prods if _is_candidate_relevant(product_name, p)]
        for p in filtered:
            all_candidates[p["id"]] = p

        # 若不是 Poweris 明确映射，且同系列存在多个子产品（如 VG710 / VG710-H / VG710-M），仅检查文件名是否明确指向某个子产品
        if not from_poweris and len(filtered) > 1:
            sub_hit = _pick_more_specific_subproduct(q, filtered, file_path)
            if sub_hit:
                return sub_hit

        # 精确匹配（publish 优先于 draft；同名多条时不猜测）
        q_norm = _norm_prod(q)
        exact = [p for p in filtered if _norm_prod(p["name"]) == q_norm or _norm_prod(p["slug"]) == q_norm]
        if len(exact) == 1:
            return exact[0]
        pub_exact = [p for p in exact if p.get("status") == "publish"]
        if len(pub_exact) == 1:
            return pub_exact[0]
        if len(pub_exact) > 1 or len(exact) > 1:
            dup_names = [f"{p['name']}(ID={p['id']},{p.get('status')})" for p in (pub_exact or exact)[:5]]
            log(f"跳过: '{q}' 命中多个同名 WP 产品 {dup_names}，无法唯一确定")
            return None

    candidates = list(all_candidates.values())
    if not candidates:
        log(f"官网产品列表中无匹配: {product_name}")
        return None

    near_names = [c["name"] for c in candidates if c.get("status") == "publish"][:5] or [c["name"] for c in candidates[:5]]
    log(f"跳过: 官网无精确匹配产品 '{product_name}'（相近候选: {near_names}，已禁用模糊/AI 选品）")
    return None


def extract_ordering_section(md_text: str) -> tuple:
    """从规格书 Markdown 中切出 Ordering / 订购指南 / Standard Model List 章节。

    返回 (section_heading, section_text)。若未找到明显标题，回退返回文档尾部含表格的区域。
    """
    lines = md_text.splitlines()
    headings = []
    for idx, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            headings.append((idx, len(m.group(1)), m.group(2).strip()))

    best_blocks = []
    for pos, (start_idx, level, title) in enumerate(headings):
        title_low = title.lower()
        if any(kw in title_low for kw in ORDERING_HEADING_KEYWORDS):
            # 截取到下一个同级或更高级标题
            end_idx = len(lines)
            for next_idx, next_level, _ in headings[pos + 1:]:
                if next_level <= level:
                    end_idx = next_idx
                    break
            block = "\n".join(lines[start_idx:end_idx]).strip()
            # 优先包含表格特征的块（|---| 或 <table）
            has_table = ("|" in block) or ("<table" in block.lower())
            # Standard Model List 优先级高于宽泛的 Ordering
            prio = 2 if ("standard model" in title_low or "标准型号" in title_low or "model list" in title_low) else 1
            best_blocks.append((prio, 1 if has_table else 0, start_idx, title, block))

    if best_blocks:
        # 若命中多个订购相关章节，优先取最高优先级且含表格的；若同一大节含子节则保留完整大节
        best_blocks.sort(key=lambda x: (x[1], x[0], len(x[4])), reverse=True)
        _, _, _, title, block = best_blocks[0]
        # 防止超长，保留前 14000 字符足够覆盖 40+ 行表格
        return title, block[:14000]

    # 兜底：无标准标题时，取文档后半段（通常订购表在规格书末尾）
    tail = md_text[-10000:]
    return "(文档末尾自动检测)", tail


def ai_extract_and_clean_models(section_text: str, product_name: str, lang: str, doc_path: str) -> dict:
    """使用 DeepSeek 识别并清洗标准型号列表，输出严格 JSON。

    返回:
      {
        "status": "OK" | "SKIP",
        "reason": "...",
        "source_heading": "...",
        "headers": [...],
        "rows": [[...], ...]
      }
    """
    sys_prompt = (
        "你是映翰通（InHand Networks）产品文档数据清洗专家。请分析提供的产品规格书订购章节，完成「识别 + 结构化清洗」：\n"
        "一、判断是否为【可供直接订购的成品型号列表】（Standard Model List / Ordering Guide / Product Models / 标准型号列表）：\n"
        "- 以下情况必须返回 status=\"SKIP\"：\n"
        "  1) 命名规则/编码说明表（例如表头是 Field/Code/Description，或整张表只有模板占位符如 IR315-NRQ2-<WLAN/NA>-<S/NA> 且表头全是占位符说明）；\n"
        "  2) 基础型号与独立选项拆分表（如 -x/-y 选型拼接表，如 Mo 68A，表格不直接给出完整可订购型号）；\n"
        "  3) 配件清单（Accessories / Optional Accessories / Standard Package）；\n"
        "  4) 纯技术参数表或根本没有型号表格。\n"
        "- 重要区分：如果同一章节内【既有】列出完整成品/基础型号的主表（例如 EC312-B-LQA3、EC942-H-FQ39 等多行完整型号），【又附带】扩展模块/操作系统/命名规则说明小表，必须提取主表并返回 status=\"OK\"，忽略附带小表；只有当全文完全没有完整成品型号表时才返回 SKIP。\n"
        "- 注意：如果表格列出的是具体成品型号（即使个别型号后缀带官方 <WLAN/NA> 等可选标记），仍属于合法成品型号表，应返回 status=\"OK\"。\n\n"
        "二、当 status=\"OK\" 时的清洗规则（极其严格）：\n"
        "1) headers：清洗后的表头字符串数组，去掉 **加粗**、多余空格、HTML 标签；保留 <WMNN>、<IO/NA> 等技术占位符；严禁翻译原文语言。\n"
        "2) rows：二维字符串数组，每行长度必须严格等于 headers 长度。\n"
        "3) 若原文是 HTML 表格且存在 rowspan / colspan 合并单元格，请展开并把合并值填充到对应每一行/列。\n"
        "4) 去掉单元格中的 **加粗**、多余换行和无意义 HTML 标签；单元格内合理换行可保留 <br>。\n"
        "5) 剔除混在表格最后一行或中间的纯备注/脚注行（如 '* Note: ...'）。\n"
        "6) 【红线】严禁修改、补全、猜测、省略或翻译第 1 列（型号编码）中的任何一个字符！必须与原文逐字一致。\n\n"
        "请仅输出严格 JSON（不要任何解释文字）：\n"
        '{"status":"OK|SKIP","reason":"20字内中文原因","source_heading":"表格所在标题","headers":["..."],"rows":[["..."]]}'
    )
    user_prompt = (
        f"产品名: {product_name}\n"
        f"文档语言: {lang}\n"
        f"文档路径: {doc_path}\n"
        f"--- 章节原文开始 ---\n{section_text}\n--- 章节原文结束 ---"
    )
    raw = _llm_chat(
        [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=4096,
        timeout=120,
    )
    data = _parse_json_from_llm(raw)
    data["status"] = str(data.get("status", "SKIP")).upper()
    return data


def _strip_markup_for_verify(text: str) -> str:
    """去掉 Markdown/HTML 标记和空白，用于原文型号精确回查。"""
    s = html_lib.unescape(str(text or ""))
    s = re.sub(r"<br\s*/?>", "", s, flags=re.IGNORECASE)
    s = re.sub(r"</?(?:b|strong|i|em|code|span|p|div|sup|sub|a|td|th|tr)[^>]*>", "", s, flags=re.IGNORECASE)
    s = s.replace("**", "").replace("__", "").replace("`", "").replace("\\", "")
    # 兼容 Unicode 尖括号与 ASCII 尖括号
    s = s.replace("‹", "<").replace("›", ">")
    s = re.sub(r"\s+", "", s)
    return s


def validate_extracted_table(extracted: dict, raw_md_text: str):
    """确定性护栏校验：结构完整性 + 零幻觉原文型号精确回查。校验失败抛出 GuardError。"""
    headers = extracted.get("headers")
    rows = extracted.get("rows")
    if not isinstance(headers, list) or not headers:
        raise GuardError("表头为空或非列表")
    if not isinstance(rows, list) or not rows:
        raise GuardError("数据行为空或非列表")

    ncols = len(headers)
    clean_headers = [str(h or "").strip() for h in headers]
    if all(h == "" for h in clean_headers):
        raise GuardError("表头全为空字符串")

    raw_norm = _strip_markup_for_verify(raw_md_text)
    bad_models = []
    clean_rows = []

    for idx, row in enumerate(rows, start=1):
        if not isinstance(row, list):
            raise GuardError(f"第 {idx} 行不是数组")
        if len(row) != ncols:
            raise GuardError(f"第 {idx} 列数不匹配：期望 {ncols} 列，实际 {len(row)} 列")
        c_row = [re.sub(r"<br\s*/?>", "<br>", str(c or "").strip(), flags=re.IGNORECASE) for c in row]
        model_cell = c_row[0]
        if not model_cell:
            raise GuardError(f"第 {idx} 行第 1 列（型号）为空")

        # 零幻觉回查：第 1 列（若含 <br> 拆开逐段查）必须在原文精确出现
        parts = [p.strip() for p in re.split(r"<br\s*/?>|\n", model_cell, flags=re.IGNORECASE) if p.strip()]
        for part in parts:
            norm_part = _strip_markup_for_verify(part)
            if norm_part and norm_part not in raw_norm:
                bad_models.append(f"Row#{idx}: {part}")
        clean_rows.append(c_row)

    if bad_models:
        raise GuardError(
            f"零幻觉护栏拦截：以下 {len(bad_models)} 个型号未在原文精确出现 → {bad_models[:5]}"
        )

    extracted["headers"] = clean_headers
    extracted["rows"] = clean_rows


def get_existing_models(product_id: int, site: str) -> dict:
    """读取线上现有 _inhand_standard_models_json（用于变化比对与熔断判断）。

    读取失败（HTTP 非 200、网络/JSON 异常）直接抛 RuntimeError 熔断，
    绝不返回 None 以免绕过来路文档护栏与 >50% 行数骤降保护。
    仅当 HTTP 200 且线上确实尚无该 meta 字段时才返回 None（首次写入）。
    """
    wp_url = SITES[site]["wp_url"]
    headers = _wp_headers(site)
    try:
        r = requests.get(
            f"{wp_url}/wp-json/wp/v2/product/{product_id}",
            headers=headers,
            params={"context": "edit"},
            timeout=30,
        )
    except Exception as e:
        raise RuntimeError(
            f"读取线上现有标准型号异常 (product_id={product_id}, site={site}): {e}"
        ) from e

    if r.status_code != 200:
        raise RuntimeError(
            f"读取线上现有标准型号失败 HTTP {r.status_code} (product_id={product_id}, site={site})，中止写入以免绕过护栏"
        )

    try:
        meta = (r.json() or {}).get("meta") or {}
        raw = meta.get(META_KEY, "")
        if not raw:
            return None
        return json.loads(raw) if isinstance(raw, str) else raw
    except Exception as e:
        raise RuntimeError(
            f"解析线上现有标准型号 meta 异常 (product_id={product_id}, site={site}): {e}"
        ) from e


def _norm_cell_for_diff(val: str) -> str:
    s = re.sub(r"<br\s*/?>", "<br>", str(val or "").strip(), flags=re.IGNORECASE)
    s = re.sub(r"\s*<br>\s*", "<br>", s)
    return re.sub(r"\s+", " ", s)


def _norm_table_for_diff(headers: list, rows: list) -> dict:
    return {
        "headers": [_norm_cell_for_diff(h) for h in (headers or [])],
        "rows": [[_norm_cell_for_diff(c) for c in r] for r in (rows or [])],
    }


def _same_doc_series(old_doc: str, new_doc: str) -> bool:
    """判断两份规格书路径是否属于同一产品同一子系列（允许同目录下版本号 V1.0→V1.1 升级，拦截跨子目录如 General/M12 vs 4G Version）。"""
    if not old_doc or old_doc in ("manual", "手动维护 / 未绑定"):
        return True
    old_p = old_doc.replace("\\", "/").strip()
    new_p = new_doc.replace("\\", "/").strip()
    if old_p == new_p:
        return True
    old_dir, old_name = os.path.split(old_p)
    new_dir, new_name = os.path.split(new_p)
    if old_dir.lower() != new_dir.lower():
        return False
    # 同目录下去掉版本号后缀（_V1.0 / -V2.1 等）对比主干
    strip_ver = lambda fn: re.sub(r"[\s_\-]*v\d+(?:\.\d+)*", "", fn.lower())
    return strip_ver(old_name) == strip_ver(new_name)


def _same_product_datasheets(old_doc: str, new_doc: str) -> bool:
    """判断两份路径是否同属同一语言、同一产品的 Datasheets 目录。"""
    old_parts = [p for p in old_doc.replace("\\", "/").strip().lstrip("./").split("/") if p]
    new_parts = [p for p in new_doc.replace("\\", "/").strip().lstrip("./").split("/") if p]
    if len(old_parts) < 5 or len(new_parts) < 5:
        return False
    return (
        old_parts[0].lower() == "docs"
        and new_parts[0].lower() == "docs"
        and old_parts[1].lower() == new_parts[1].lower()
        and old_parts[2].lower() == new_parts[2].lower()
        and old_parts[3].lower() == "datasheets"
        and new_parts[3].lower() == "datasheets"
    )


REPO_ROOT = Path(__file__).resolve().parents[2]


def _repo_file_exists(rel_path: str) -> bool:
    """检查相对仓库根路径的文件当前是否仍存在于磁盘。"""
    p = rel_path.replace("\\", "/").strip().lstrip("./")
    if not p:
        return False
    return (REPO_ROOT / p).is_file()


def check_diff_and_circuit_breaker(
    new_headers: list, new_rows: list, existing: dict, force: bool = False, new_source_doc: str = ""
) -> str:
    """对比线上数据并执行双重保护（来源文档一致性护栏 + 行数骤降熔断）。

    返回:
      "NO_CHANGE"  - 内容完全一致，跳过上传
      "UPDATE"     - 有变化且通过所有护栏，允许上传
    若触发护栏，抛出 GuardError。
    """
    if not existing or not existing.get("rows"):
        return "UPDATE"

    old_source = str(existing.get("source_doc") or "").strip()
    if not force and new_source_doc and old_source and not _same_doc_series(old_source, new_source_doc):
        if _same_product_datasheets(old_source, new_source_doc) and not _repo_file_exists(old_source):
            log(f"来源文档已改名/替换（旧文件 '{old_source}' 已不在仓库中），自动切换绑定至 '{new_source_doc}'")
        else:
            raise GuardError(
                f"来源冲突拦截：线上已绑定 '{old_source}'，本次为不同子系列文档 '{new_source_doc}'，避免多规格书互相覆盖（确需切换请加 --force）"
            )

    old_norm = _norm_table_for_diff(existing.get("headers", []), existing.get("rows", []))
    new_norm = _norm_table_for_diff(new_headers, new_rows)
    if not force and old_norm == new_norm:
        return "NO_CHANGE"

    old_cnt = len(old_norm["rows"])
    new_cnt = len(new_norm["rows"])
    if not force and old_cnt >= 4 and new_cnt < old_cnt * 0.5:
        raise GuardError(
            f"熔断拦截：型号行数骤降超过 50%（线上 {old_cnt} 行 → 本次 {new_cnt} 行），如确需大幅删减请加 --force"
        )
    return "UPDATE"


def upload_models(product_id: int, site: str, payload: dict):
    """调用 POST /wp-json/inhand-models/v1/sync 写入型号数据（失败重试 3 次）。"""
    wp_url = SITES[site]["wp_url"]
    url = f"{wp_url}/wp-json/inhand-models/v1/sync"
    headers = _wp_headers(site)
    headers["Content-Type"] = "application/json"

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            r = requests.post(url, headers=headers, json=payload, timeout=30)
            if r.status_code == 200:
                resp = r.json()
                log(f"写入成功: product_id={product_id}, row_count={resp.get('row_count')}")
                return resp
            log(f"写入失败 (attempt {attempt}/{max_retries}): HTTP {r.status_code} {r.text[:200]}")
        except Exception as e:
            log(f"写入异常 (attempt {attempt}/{max_retries}): {e}")
        if attempt < max_retries:
            time.sleep(3)
    raise RuntimeError(f"POST {url} 重试 {max_retries} 次后仍失败")


def process_file(file_path: str, dry_run: bool = False, force: bool = False) -> dict:
    """处理单个规格书文件，返回结果摘要 dict。"""
    if is_special_datasheet(file_path):
        log(f"跳过: special 目录文件不同步官网 ({file_path})")
        return {"file": file_path, "outcome": "SKIP_SPECIAL"}

    info = parse_path(file_path)
    if not info:
        log(f"跳过: 无法从路径解析语言/产品: {file_path}")
        return {"file": file_path, "outcome": "SKIP_PATH"}

    site = info["site"]
    product_name = info["product"]
    subdir = info["subdir"]
    repo_path = info["repo_path"]
    log(f"开始处理: {repo_path} (site={site}, product={product_name}, subdir={subdir or '-'})")

    md_text = Path(file_path).read_text(encoding="utf-8", errors="replace")

    # 1. 定位 WP 产品
    product = find_product_by_name(product_name, site, md_content=md_text, subdir=subdir, file_path=repo_path)
    if not product:
        log(f"跳过: 官网未匹配到产品 {product_name} (subdir={subdir})")
        return {"file": repo_path, "outcome": "SKIP_NO_PRODUCT"}
    log(f"匹配产品: {product['name']} (ID={product['id']}, slug={product.get('slug', '')})")

    # 2. 切出订购/型号章节
    sec_heading, sec_text = extract_ordering_section(md_text)
    log(f"切出章节: '{sec_heading}' ({len(sec_text)} chars)")

    # 3. AI 识别 + 清洗
    extracted = ai_extract_and_clean_models(sec_text, product["name"], site, repo_path)
    if extracted.get("status") != "OK":
        log(f"AI 判定跳过 (SKIP): {extracted.get('reason', '')}")
        return {
            "file": repo_path,
            "product_id": product["id"],
            "product_name": product["name"],
            "outcome": "SKIP_AI",
            "reason": extracted.get("reason", ""),
        }

    # 4. 确定性护栏（结构 + 零幻觉原文回查）
    validate_extracted_table(extracted, md_text)
    headers = extracted["headers"]
    rows = extracted["rows"]
    source_heading = extracted.get("source_heading") or sec_heading
    log(f"护栏通过: {len(headers)} 列 × {len(rows)} 行 | 表头: {headers}")

    # 5. 线上比对 + 来源一致性与熔断检查
    existing = get_existing_models(product["id"], site)
    existing_cnt = len((existing or {}).get("rows") or [])
    decision = check_diff_and_circuit_breaker(headers, rows, existing, force=force, new_source_doc=repo_path)
    if decision == "NO_CHANGE":
        log(f"线上对比无变化（均 {len(rows)} 行），跳过上传")
        return {
            "file": repo_path,
            "product_id": product["id"],
            "product_name": product["name"],
            "outcome": "NO_CHANGE",
            "rows": len(rows),
            "existing_rows": existing_cnt,
        }

    payload = {
        "product_id": product["id"],
        "headers": headers,
        "rows": rows,
        "source_doc": repo_path,
        "source_heading": source_heading,
    }

    if dry_run:
        log(f"[DRY-RUN] 将更新产品 {product['name']} (ID={product['id']}): 线上 {existing_cnt} 行 → 本次 {len(rows)} 行")
        log(f"[DRY-RUN] 前 3 行预览: {rows[:3]}")
        return {
            "file": repo_path,
            "product_id": product["id"],
            "product_name": product["name"],
            "outcome": "DRY_RUN_UPDATE",
            "headers": headers,
            "rows": len(rows),
            "existing_rows": existing_cnt,
            "sample": rows[:2],
        }

    upload_models(product["id"], site, payload)
    return {
        "file": repo_path,
        "product_id": product["id"],
        "product_name": product["name"],
        "outcome": "UPDATED",
        "rows": len(rows),
        "existing_rows": existing_cnt,
    }


def main():
    parser = argparse.ArgumentParser(description="规格书标准型号列表自动同步（AI 清洗 + 零幻觉护栏）")
    parser.add_argument("--md-path", help="指定单个 md 文件路径（跳过 git diff）")
    parser.add_argument("--dry-run", action="store_true", help="干跑模式：仅识别、清洗、校验与对比，不写线上")
    parser.add_argument("--force", action="store_true", help="强制上传（跳过无变化检测与行数骤降熔断）")
    args = parser.parse_args()

    log("=== 标准型号列表自动同步 ===")
    if args.md_path:
        files = [args.md_path]
    else:
        files = get_changed_datasheet_files()

    if not files:
        log("没有变更的 Datasheets md 文件")
        return

    # 跳过安全守门标记的小规模空壳文件（不阻断同批其他正常文件）
    skip_list_path = os.environ.get("SEC_GATE_SKIP_FILE", "").strip()
    sec_skip_set = set()
    if skip_list_path and Path(skip_list_path).is_file():
        sec_skip_set = {
            ln.strip().replace("\\", "/").lstrip("./")
            for ln in Path(skip_list_path).read_text(encoding="utf-8", errors="replace").splitlines()
            if ln.strip()
        }

    log(f"待处理 {len(files)} 个文件（dry_run={args.dry_run}, force={args.force}）")
    stats = {"updated": 0, "no_change": 0, "skipped": 0, "blocked": 0, "failed": 0}

    for f in files:
        try:
            norm_f = f.replace("\\", "/").lstrip("./")
            if norm_f in sec_skip_set:
                log(f"跳过: 安全守门已标记跳过空壳规格书 ({f})")
                stats["skipped"] += 1
                continue

            res = process_file(f, dry_run=args.dry_run, force=args.force)
            out = res.get("outcome", "")
            if out in ("UPDATED", "DRY_RUN_UPDATE"):
                stats["updated"] += 1
            elif out == "NO_CHANGE":
                stats["no_change"] += 1
            else:
                stats["skipped"] += 1
        except GuardError as ge:
            log(f"护栏拦截 [{f}]: {ge}")
            stats["blocked"] += 1
        except Exception as e:
            log(f"执行失败 [{f}]: {e}")
            stats["failed"] += 1

    log(
        f"=== 同步完成 === 更新/拟更新: {stats['updated']}, 无变化: {stats['no_change']}, "
        f"跳过: {stats['skipped']}, 护栏拦截: {stats['blocked']}, 失败: {stats['failed']}"
    )
    if stats["failed"] > 0 or stats["blocked"] > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
