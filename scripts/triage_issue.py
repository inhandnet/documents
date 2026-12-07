#!/usr/bin/env python3
"""GitHub Issues 自动分诊、打标、指派与评论指令处理脚本（纯标准库，零外部依赖）。

与 inhandnet/documents 现有标签体系对齐：
  - 复用仓库已有的 `series:<系列>` 标签（#C5DEF5，如 series:ER / series:EC / series:IG 等），
    不另造第二套 product:* 标签：
      * 销售 Agent 提来已带 `series:*` 的单子直接沿用；
      * 未带 `series:*`（如网站反馈推送）的单子由 DeepSeek 结合仓库实时 `series:*` 列表
        与 docs/product-catalog.json 自动识别并补打。
  - 补充归类标签：`type:补资料`（产品经理）/ `type:修Bug`（技术支持代表），
    并把网站推送的 `type:doc-gap` / `type:doc-bug` 统一归一为中文标签。
  - 补充状态标签：`status:待处理` / `status:wontfix`。
  - 根据 ISSUE_OWNERS_JSON（GitHub Variables/Secrets 注入，按 series 名称 1:1 映射，
    并支持 product_exact 单型号覆盖）自动指派 Assignee，绝不向公开日志打印映射表原文。
  - 支持授权的只读协作者在评论区回复 `/wontfix 原因：...` 自动关闭工单，以及 `/reopen` 重开。

用法：
  python scripts/triage_issue.py --issue 107
  python scripts/triage_issue.py --issue 107 --dry-run
  python scripts/triage_issue.py --backfill [--force] [--dry-run]
  python scripts/triage_issue.py --handle-comment [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = REPO_ROOT / "docs" / "product-catalog.json"

DEFAULT_REPO = "inhandnet/documents"
DEFAULT_LLM_URL = "https://llm-tg3jkhnwwk1q7xif.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/chat/completions"
DEFAULT_LLM_MODEL = "deepseek-v4-flash"

# 跳过运维/系统告警类标签，不打扰产品经理与技术支持
SKIP_LABELS = {"eol-sync", "ops-alert", "no-triage"}

# 标签定义（名称 -> (颜色hex无#, 描述)）
LABEL_SPECS = {
    "type:补资料": ("1d76db", "需产品经理补充规格/认证/型号/配件等资料"),
    "type:修Bug": ("d93f0b", "需技术支持修正目录错位/笔误/矛盾/链接等文档问题"),
    "status:待处理": ("fbca04", "已分诊待跟进"),
    "status:wontfix": ("cfd3d7", "经确认无法处理或不予修改"),
}
SERIES_LABEL_COLOR = "C5DEF5"  # 与仓库现有 series:* 标签配色保持一致
TRIAGE_MARKER = "<!-- auto-triage -->"

# 兼容网站反馈（sf-push-github.php）预打的英文归类标签
PRE_TYPE_MAP = {
    "type:doc-gap": "补资料",
    "type:补资料": "补资料",
    "type:doc-bug": "修Bug",
    "type:修Bug": "修Bug",
}
LEGACY_TYPE_LABELS = {"type:doc-gap", "type:doc-bug"}

# 产品型号 → 常见系列名映射兜底（当仓库尚无对应 series:* 时仍能归入合理系列）
EXTRA_SERIES_HINTS = [
    ("InCloud Manager", ("InCloudManager", "InCloud Manager", "小星云管家", "XINGYUN-MANAGER")),
    ("InConnect", ("InConnect", "InConnect-Service")),
    ("DeviceLive", ("DeviceLive",)),
    ("Device Manager", ("Device-Manager", "Device Manager")),
    ("InFMS Cloud", ("InFMS-Cloud", "InFMS Cloud")),
    ("InBOX", ("InBOX",)),
    ("InPAD", ("InPAD",)),
    ("InDTU", ("InDTU",)),
    ("InBOT", ("InBOT",)),
    ("InCam", ("InCam",)),
    ("LoRaWAN", ("LoRaWAN-Terminals", "LoRaWAN")),
    ("Mo", ("MO62A", "MO68A", "Mo 62A", "Mo 68A")),
    ("EAP", ("EAP",)),
    ("OAP", ("OAP",)),
    ("CPE", ("CPE",)),
    ("FWA", ("FWA",)),
    ("ODU", ("ODU",)),
    ("ISM", ("ISM",)),
    ("ISE", ("ISE",)),
    ("EC", ("EC",)),
    ("ER", ("ER",)),
    ("ES", ("ES",)),
    ("CR", ("CR",)),
    ("IG", ("IG",)),
    ("IR", ("IR",)),
    ("VG", ("VG",)),
    ("VR", ("VR",)),
    ("VT", ("VT",)),
    ("FV", ("FV",)),
    ("MG", ("MG",)),
]


# ========== GitHub REST API 工具 ==========
def gh_request(method: str, path: str, token: str, payload: dict | None = None):
    url = f"https://api.github.com{path}"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "inhand-documents-triage/2.0")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", "application/json; charset=utf-8")
    last_err: Exception | None = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, (json.loads(raw) if raw.strip() else None)
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            try:
                parsed = json.loads(raw) if raw.strip() else raw
            except ValueError:
                parsed = raw
            return e.code, parsed
        except urllib.error.URLError as e:
            last_err = e
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
                continue
            return 0, f"URLError: {e}"
    return 0, f"URLError: {last_err}"


def fetch_repo_series(repo: str, token: str) -> list[str]:
    """实时拉取仓库已存在的 series:* 标签，返回去掉前缀后的系列名列表（保持原大小写）。"""
    series_names: list[str] = []
    page = 1
    while True:
        code, items = gh_request("GET", f"/repos/{repo}/labels?per_page=100&page={page}", token)
        if code != 200 or not isinstance(items, list) or not items:
            break
        for lb in items:
            name = str(lb.get("name") or "")
            if name.startswith("series:") and len(name) > 7:
                s = name[7:].strip()
                if s and s not in series_names:
                    series_names.append(s)
        if len(items) < 100:
            break
        page += 1
    return sorted(series_names, key=lambda x: x.lower())


def ensure_label(repo: str, token: str, name: str, dry_run: bool) -> None:
    if dry_run:
        return
    if name in LABEL_SPECS:
        color, desc = LABEL_SPECS[name]
    elif name.startswith("series:"):
        color, desc = SERIES_LABEL_COLOR, f"产品系列 {name.split(':', 1)[1]}"
    else:
        color, desc = "ededed", ""
    # POST 若已存在会返回 422 already_exists，静默忽略即可
    gh_request("POST", f"/repos/{repo}/labels", token, {
        "name": name,
        "color": color,
        "description": desc,
    })


# ========== 产品目录加载与型号/系列归一 ==========
def load_catalog() -> tuple[list[dict], dict[str, str]]:
    """返回 (products列表, lower(id/alias/display_name) -> canonical_id 映射表)。"""
    if not CATALOG_PATH.is_file():
        return [], {}
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)
    products = data.get("products", [])
    lookup: dict[str, str] = {}
    for p in products:
        pid = str(p.get("id", "")).strip()
        if not pid or pid in ("EOL-Products", "EOL Products"):
            continue
        keys = [pid]
        keys.extend(str(a).strip() for a in (p.get("aliases") or []) if a)
        keys.extend(str(v).strip() for v in (p.get("display_names") or {}).values() if v)
        keys.extend(str(sf).strip() for sf in (p.get("source_folders") or []) if sf)
        for k in keys:
            lookup.setdefault(k.lower(), pid)
    return products, lookup


def normalize_product(raw_name: str, lookup: dict[str, str]) -> str:
    s = raw_name.strip()
    if not s:
        return ""
    sl = s.lower()
    if sl in lookup:
        return lookup[sl]
    if "-" in s:
        head = s.split("-", 1)[0].strip().lower()
        if head in lookup:
            return lookup[head]
    compact = re.sub(r"[\s_\-]+", "", sl)
    for k, pid in lookup.items():
        if re.sub(r"[\s_\-]+", "", k) == compact:
            return pid
    return s


def normalize_series_name(raw: str, repo_series: list[str]) -> str:
    """把系列名或型号名归一到仓库现有的 series:* 名称（优先复用仓库已有大小写）。"""
    s = raw.strip()
    if s.lower().startswith("series:"):
        s = s[7:].strip()
    if not s:
        return ""

    # 1) 精确匹配仓库已有 series（忽略大小写和空格/连字符差异）
    repo_ci = {x.lower(): x for x in repo_series}
    repo_compact = {re.sub(r"[\s_\-]+", "", x.lower()): x for x in repo_series}
    if s.lower() in repo_ci:
        return repo_ci[s.lower()]
    sc = re.sub(r"[\s_\-]+", "", s.lower())
    if sc in repo_compact:
        return repo_compact[sc]

    # 2) 按已有 series 从长到短做前缀匹配（例如 ER815 -> ER，IG502-FQ58 -> IG，Mo 62A -> Mo）
    for existing in sorted(repo_series, key=len, reverse=True):
        ec = re.sub(r"[\s_\-]+", "", existing.lower())
        if len(ec) >= 2 and sc.startswith(ec):
            # 确保前缀后不是连续英文字母（防止 EC 误匹配 ECloud，或 IR 误匹配 IRouter）
            rest = sc[len(ec):]
            if not rest or rest[0].isdigit():
                return existing

    # 3) 查扩展提示表（如 InCloudManager -> InCloud Manager，ISM5010D -> ISM）
    for canonical, aliases in EXTRA_SERIES_HINTS:
        for a in aliases:
            ac = re.sub(r"[\s_\-]+", "", a.lower())
            if sc == ac or (len(ac) >= 2 and sc.startswith(ac) and (len(sc) == len(ac) or sc[len(ac)].isdigit())):
                # 如果该系列在仓库里已有不同大小写，优先用仓库大小写
                return repo_ci.get(canonical.lower(), canonical)

    return s


def extract_products_from_text(text: str, lookup: dict[str, str]) -> list[str]:
    found: list[str] = []
    for key in sorted(lookup.keys(), key=len, reverse=True):
        if len(key) < 3:
            continue
        if re.search(rf"(?<![A-Za-z0-9]){re.escape(key)}(?![A-Za-z0-9])", text, re.IGNORECASE):
            pid = lookup[key]
            if pid not in found:
                found.append(pid)
            if len(found) >= 5:
                break
    return found


def build_catalog_prompt_text(products: list[dict]) -> str:
    lines = []
    for p in products:
        pid = p.get("id", "")
        if not pid or pid in ("EOL-Products", "EOL Products"):
            continue
        aliases = [a for a in (p.get("aliases") or []) if a and a != pid]
        lines.append(f"{pid} (别名: {', '.join(aliases[:4])})" if aliases else pid)
    return "\n".join(lines)


# ========== 负责人映射加载（严格不打印原文） ==========
def load_owners() -> dict:
    raw = os.environ.get("ISSUE_OWNERS_JSON", "").strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except ValueError:
        print("[WARN] ISSUE_OWNERS_JSON is not valid JSON; skipping auto-assign.")
        return {}


def _as_user_list(val) -> list[str]:
    if isinstance(val, str):
        return [u.strip().lstrip("@") for u in val.split(",") if u.strip()]
    if isinstance(val, list):
        return [str(u).strip().lstrip("@") for u in val if str(u).strip()]
    return []


def resolve_assignees(
    series_list: list[str],
    products: list[str],
    categories: list[str],
    owners: dict,
) -> list[str]:
    if not owners:
        return []

    chosen: list[str] = []
    series_map = owners.get("series") or {}
    product_exact = owners.get("product_exact") or {}
    product_prefixes = owners.get("product_prefixes") or {}
    bug_assignees = _as_user_list(owners.get("bug_assignees"))
    fallback_assignees = _as_user_list(owners.get("fallback_assignees"))

    series_ci = {re.sub(r"[\s_\-]+", "", str(k).lower()): _as_user_list(v) for k, v in series_map.items()}
    exact_ci = {str(k).lower(): _as_user_list(v) for k, v in product_exact.items()}
    prefixes_sorted = sorted(
        [(str(k).lower(), _as_user_list(v)) for k, v in product_prefixes.items() if k],
        key=lambda kv: len(kv[0]),
        reverse=True,
    )

    if "补资料" in categories:
        matched_any_pm = False

        # ① 单型号精确覆盖优先（例如 EC5550 单独指派给 AI 产品经理）
        exact_covered_series: set[str] = set()
        for prod in products:
            pl = prod.lower()
            if pl in exact_ci and exact_ci[pl]:
                chosen.extend(exact_ci[pl])
                matched_any_pm = True
                # 记录该型号对应的前缀，若仅此单型号则不再重复叠系列 PM
                m_pref = re.match(r"^([a-z]+)", pl)
                if m_pref:
                    exact_covered_series.add(m_pref.group(1))

        # ② 按仓库标准 series:* 名称匹配（主路由方式）
        for ser in series_list:
            sc = re.sub(r"[\s_\-]+", "", ser.lower())
            if sc in exact_covered_series and len(products) == 1:
                continue
            if sc in series_ci and series_ci[sc]:
                chosen.extend(series_ci[sc])
                matched_any_pm = True

        # ③ 向后兼容 product_prefixes（如果用户配了前缀映射）
        if not matched_any_pm and prefixes_sorted:
            for item in products + series_list:
                il = item.lower()
                for pref, users in prefixes_sorted:
                    if il.startswith(pref) and users:
                        chosen.extend(users)
                        matched_any_pm = True
                        break

        if not matched_any_pm and fallback_assignees:
            chosen.extend(fallback_assignees)

    if "修Bug" in categories:
        if bug_assignees:
            chosen.extend(bug_assignees)
        elif fallback_assignees and not chosen:
            chosen.extend(fallback_assignees)

    if not chosen and fallback_assignees:
        chosen.extend(fallback_assignees)

    # 去重保序，GitHub 单条 Issue 最多指派 10 人
    dedup: list[str] = []
    seen: set[str] = set()
    for u in chosen:
        ul = u.lower()
        if ul not in seen:
            seen.add(ul)
            dedup.append(u)
    return dedup[:10]


def collect_authorized_users(owners: dict) -> set[str]:
    """收集所有允许执行 /wontfix /reopen 评论指令的账号（小写集合）。"""
    allowed: set[str] = set()
    for key in ("wontfix_allowed", "bug_assignees", "fallback_assignees"):
        for u in _as_user_list(owners.get(key)):
            allowed.add(u.lower())
    for map_key in ("series", "product_exact", "product_prefixes"):
        mapping = owners.get(map_key) or {}
        if isinstance(mapping, dict):
            for v in mapping.values():
                for u in _as_user_list(v):
                    allowed.add(u.lower())
    return allowed


# ========== 规则兜底分类（无 LLM Key 或 LLM 异常时启用） ==========
def fallback_classify(
    title: str,
    body: str,
    repo_series: list[str],
    lookup: dict[str, str],
) -> dict:
    text = f"{title}\n{body}"
    products = extract_products_from_text(text, lookup)
    series_found: list[str] = []
    for p in products:
        s = normalize_series_name(p, repo_series)
        if s and s not in series_found:
            series_found.append(s)
    # 若文本里直接提了系列名（如 "ER 系列"、"小星云管家"）
    for s in repo_series:
        if re.search(rf"(?<![A-Za-z0-9]){re.escape(s)}(?![A-Za-z0-9])", text, re.IGNORECASE):
            if s not in series_found:
                series_found.append(s)

    cats: list[str] = []
    gap_kw = ("缺少", "缺失", "未写", "未说明", "补充", "补上", "订购型号", "订货", "认证", "证书", "检测报告", "配件", "物料号", "装箱清单", "规格书", "型号规则", "不含")
    bug_kw = ("放进", "移走", "不一致", "矛盾", "笔误", "错别字", "错误", "死链", "404", "乱码", "显示异常", "排版", "重复", "bug")
    if any(k in text for k in gap_kw):
        cats.append("补资料")
    if any(k in text.lower() for k in bug_kw):
        cats.append("修Bug")
    if not cats:
        cats = ["补资料"]
    return {
        "series": series_found[:5],
        "products": products[:5],
        "categories": cats,
        "reason": "规则关键词兜底匹配（未调用 LLM）",
    }


# ========== 调用 DeepSeek / OpenAI 兼容接口分类 ==========
def llm_classify(
    title: str,
    body: str,
    repo_series: list[str],
    products_catalog: list[dict],
    lookup: dict[str, str],
) -> dict:
    api_key = os.environ.get("LLM_API_KEY", "").strip()
    api_url = os.environ.get("LLM_API_URL", DEFAULT_LLM_URL).strip() or DEFAULT_LLM_URL
    model = os.environ.get("LLM_MODEL", DEFAULT_LLM_MODEL).strip() or DEFAULT_LLM_MODEL

    if not api_key:
        print("[INFO] LLM_API_KEY not set; using rule fallback.")
        return fallback_classify(title, body, repo_series, lookup)

    series_text = ", ".join(repo_series) if repo_series else "CR, EAP, EC, ER, ES, IG, InBOX, InCloud Manager, InConnect, InDTU, IR, ISE, Mo, VG, VR, VT"
    catalog_text = build_catalog_prompt_text(products_catalog)

    system_prompt = (
        "你是映翰通（InHand Networks）产品文档仓库的 Issue 自动分诊助手。"
        "请阅读 GitHub Issue 的标题和正文，完成三件事：\n"
        "1. 识别涉及的【产品系列 series】：必须优先从给定【仓库现有系列列表】中精确选取（大小写保持一致）；"
        "   例如 ER815 -> ER，EC312/EC3320 -> EC，IG502-FQ58 -> IG，小星云管家 -> InCloud Manager，Mo 62A -> Mo。"
        "   仅当明确属于列表外的新系列（如 ISM、FWA、ODU、CPE、InPAD、FV 等）时才返回新系列名；不涉及具体产品返回空数组。\n"
        "2. 识别具体【产品型号 products】（从标准产品目录归一，如 ER815、EC3320、IG502；未提具体型号返回空数组）。\n"
        "3. 判断【处理归类 categories】（可多选，取值只能是 \"补资料\" 和 \"修Bug\"）：\n"
        "   - \"补资料\"（产品经理负责）：缺少规格参数、缺少认证/证书/检测报告、缺少订购型号/后缀规则、缺少配件/物料号/装箱清单、需确认是否支持某协议/功能、缺少某语言文档。\n"
        "   - \"修Bug\"（技术支持代表负责）：文件放错产品目录、中英文说法/参数前后矛盾、笔误/错别字、死链/图裂/格式错乱、配置步骤错误。\n"
        "   - 如果一条 Issue 同时包含两类问题（例如既缺参数，又有中英文说法不一致或放错目录），categories 同时返回 [\"补资料\", \"修Bug\"]。\n"
        "严格只输出一个 JSON 对象，不要包含 markdown 代码块或多余文字：\n"
        "{\"series\": [\"ER\"], \"products\": [\"ER815\"], \"categories\": [\"补资料\"], \"reason\": \"一句话归类依据（40字以内）\"}"
    )
    user_prompt = (
        f"【仓库现有系列列表（优先选用）】\n{series_text}\n\n"
        f"【标准产品目录（用于辅助型号识别）】\n{catalog_text}\n\n"
        f"【Issue 标题】\n{title}\n\n"
        f"【Issue 正文（截断前 3000 字）】\n{(body or '')[:3000]}"
    )

    payload = {
        "model": model,
        "temperature": 0.1,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    req = urllib.request.Request(
        api_url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
    )
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {api_key}")

    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            resp_data = json.load(resp)
        content = resp_data["choices"][0]["message"]["content"].strip()
        content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content, flags=re.IGNORECASE).strip()
        m = re.search(r"\{.*\}", content, re.DOTALL)
        parsed = json.loads(m.group(0) if m else content)
    except Exception as exc:  # noqa: BLE001
        print(f"[WARN] LLM classify failed ({exc.__class__.__name__}: {exc}); falling back to rules.")
        return fallback_classify(title, body, repo_series, lookup)

    raw_series = parsed.get("series") or []
    if isinstance(raw_series, str):
        raw_series = [raw_series]
    norm_series: list[str] = []
    for s in raw_series:
        ns = normalize_series_name(str(s), repo_series)
        if ns and ns not in norm_series:
            norm_series.append(ns)

    raw_products = parsed.get("products") or []
    if isinstance(raw_products, str):
        raw_products = [raw_products]
    norm_products: list[str] = []
    for p in raw_products:
        np = normalize_product(str(p), lookup)
        if np and np not in norm_products:
            norm_products.append(np)

    # 若 LLM 返回了型号但没填 series，由型号反推 series
    if not norm_series and norm_products:
        for p in norm_products:
            ns = normalize_series_name(p, repo_series)
            if ns and ns not in norm_series:
                norm_series.append(ns)

    raw_cats = parsed.get("categories") or []
    if isinstance(raw_cats, str):
        raw_cats = [raw_cats]
    valid_cats: list[str] = []
    for c in raw_cats:
        cs = str(c).strip()
        if cs in ("补资料", "修Bug") and cs not in valid_cats:
            valid_cats.append(cs)
    if not valid_cats:
        valid_cats = ["补资料"]

    reason = str(parsed.get("reason") or "").strip()[:80]
    return {
        "series": norm_series[:5],
        "products": norm_products[:5],
        "categories": valid_cats,
        "reason": reason,
    }


# ========== 单条 Issue 分诊执行 ==========
def triage_one(
    repo: str,
    token: str,
    issue: dict,
    repo_series: list[str],
    products_catalog: list[dict],
    lookup: dict[str, str],
    owners: dict,
    dry_run: bool,
    force: bool = False,
) -> None:
    if "pull_request" in issue:
        return
    num = int(issue["number"])
    title = str(issue.get("title") or "")
    body = str(issue.get("body") or "")
    existing_labels = [str(lb["name"]) for lb in (issue.get("labels") or [])]
    existing_set = set(existing_labels)

    if existing_set & SKIP_LABELS:
        print(f"[SKIP] #{num}: carries skip label ({existing_set & SKIP_LABELS})")
        return

    already_triaged = ("type:补资料" in existing_set or "type:修Bug" in existing_set)
    if already_triaged and not force:
        print(f"[SKIP] #{num}: already triaged")
        return

    # 1) 读取已有 series:* / product:* / type:* 标签
    pre_series: list[str] = []
    pre_products: list[str] = []
    pre_cats: list[str] = []
    for lb in existing_labels:
        if lb in PRE_TYPE_MAP and PRE_TYPE_MAP[lb] not in pre_cats:
            pre_cats.append(PRE_TYPE_MAP[lb])
        elif lb.startswith("series:") and len(lb) > 7:
            s = normalize_series_name(lb[7:], repo_series)
            if s and s not in pre_series:
                pre_series.append(s)
        elif lb.startswith("product:") and len(lb) > 8:
            raw_p = lb[8:].strip()
            np = normalize_product(raw_p, lookup)
            if np and np not in pre_products:
                pre_products.append(np)
            ns = normalize_series_name(np or raw_p, repo_series)
            if ns and ns not in pre_series:
                pre_series.append(ns)

    # 2) 调 DeepSeek 判断归类（补资料/修Bug）并补齐缺失的 series / products
    ai_res = llm_classify(title, body, repo_series, products_catalog, lookup)

    # 已有 series:*（如 sales-agent 已精准打好）直接沿用；没有时用 AI 识别结果补齐
    series_list = list(pre_series) if pre_series else list(ai_res["series"])
    series_list = series_list[:5]

    products = list(pre_products)
    for p in ai_res["products"]:
        if p not in products:
            products.append(p)
    products = products[:5]

    categories = list(pre_cats)
    for c in ai_res["categories"]:
        if c not in categories:
            categories.append(c)
    if not categories:
        categories = ["补资料"]

    # 3) 组装最终标签（归一清理旧英文 type:doc-gap/doc-bug 与临时 product:*，统一对齐 series:* + type:补资料/修Bug）
    new_labels = [
        lb for lb in existing_labels
        if lb not in LEGACY_TYPE_LABELS and not lb.startswith("product:")
    ]
    for s in series_list:
        lb = f"series:{s}"
        if lb not in new_labels:
            new_labels.append(lb)
    for c in categories:
        lb = f"type:{c}"
        if lb not in new_labels:
            new_labels.append(lb)
    if "status:wontfix" not in existing_set and "wontfix" not in existing_set and "status:待处理" not in new_labels:
        new_labels.append("status:待处理")

    # 4) 计算指派人（合并现有 assignee，不覆盖人工已指派的人）
    existing_assignees = [str(a["login"]) for a in (issue.get("assignees") or []) if a.get("login")]
    target_assignees = resolve_assignees(series_list, products, categories, owners)
    final_assignees = list(existing_assignees)
    for u in target_assignees:
        if u.lower() not in {x.lower() for x in final_assignees}:
            final_assignees.append(u)
    final_assignees = final_assignees[:10]

    print(
        f"[TRIAGE] #{num} | series={series_list} | products={products} | cats={categories} | "
        f"labels={len(new_labels)} | assignees_count={len(final_assignees)} | reason={ai_res['reason']}"
    )

    if dry_run:
        print(f"  [DRY-RUN] labels={new_labels}")
        return

    # 确保新增标签存在且配色规范
    for lb in new_labels:
        if lb not in existing_set:
            ensure_label(repo, token, lb, dry_run=False)

    # 更新标签
    code, resp = gh_request("PATCH", f"/repos/{repo}/issues/{num}", token, {"labels": new_labels})
    if code >= 300:
        print(f"[ERROR] #{num}: failed to set labels (HTTP {code}): {resp}")
        return

    # 指派 Assignee（独立请求，避免个别未加协作者的账号导致整个标签更新失败）
    if final_assignees and set(final_assignees) != set(existing_assignees):
        code_a, resp_a = gh_request(
            "POST", f"/repos/{repo}/issues/{num}/assignees", token, {"assignees": final_assignees}
        )
        if code_a >= 300:
            print(f"[WARN] #{num}: failed to set assignees (HTTP {code_a}): {resp_a}")

    # 仅首次自动分诊时留一条简洁说明评论（避免重复刷屏）
    _, comments = gh_request("GET", f"/repos/{repo}/issues/{num}/comments?per_page=30", token)
    has_marker = isinstance(comments, list) and any(
        TRIAGE_MARKER in str(c.get("body") or "") for c in comments
    )
    if not has_marker:
        series_txt = "、".join(f"`series:{s}`" for s in series_list) if series_list else "（未识别系列）"
        cat_txt = " + ".join(f"`{c}`" for c in categories)
        reason_line = f"\n- **归类依据**：{ai_res['reason']}" if ai_res["reason"] else ""
        comment_body = (
            f"{TRIAGE_MARKER}\n"
            f"### 自动分诊结果\n"
            f"- **归类**：{cat_txt}\n"
            f"- **产品系列**：{series_txt}{reason_line}\n\n"
            f"> **处理说明**：修改完上游规格书/手册并同步入库后进入验收关闭；"
            f"如经确认无法处理或不予修改，负责人可直接在下方回复 `/wontfix 原因：...` 自动关闭本工单。"
        )
        gh_request("POST", f"/repos/{repo}/issues/{num}/comments", token, {"body": comment_body})


# ========== 评论指令处理（/wontfix 原因 & /reopen） ==========
def handle_comment_event(repo: str, token: str, owners: dict, dry_run: bool) -> int:
    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    if not event_path or not Path(event_path).is_file():
        print("[ERROR] GITHUB_EVENT_PATH not found.")
        return 1

    with open(event_path, "r", encoding="utf-8") as f:
        ev = json.load(f)

    issue = ev.get("issue") or {}
    comment = ev.get("comment") or {}
    if not issue or not comment or "pull_request" in issue:
        return 0

    num = int(issue["number"])
    user = comment.get("user") or {}
    login = str(user.get("login") or "")
    user_type = str(user.get("type") or "")
    assoc = str(comment.get("author_association") or "")
    body = str(comment.get("body") or "").strip()

    if user_type == "Bot" or not body.startswith("/"):
        return 0

    first_line = body.splitlines()[0].strip()
    m_wontfix = re.match(r"^/wontfix(?:\s+(.*))?$", first_line, re.IGNORECASE)
    m_reopen = re.match(r"^/reopen(?:\s+(.*))?$", first_line, re.IGNORECASE)
    if not m_wontfix and not m_reopen:
        return 0

    # 权限校验：仓库 OWNER / MEMBER，或在 ISSUE_OWNERS_JSON 名单内，或已被指派给该 Issue
    authorized = collect_authorized_users(owners)
    issue_assignees = {str(a["login"]).lower() for a in (issue.get("assignees") or []) if a.get("login")}
    is_allowed = (
        assoc in ("OWNER", "MEMBER")
        or login.lower() in authorized
        or login.lower() in issue_assignees
    )

    if not is_allowed:
        print(f"[DENY] #{num}: unauthorized command user (assoc={assoc})")
        if not dry_run:
            gh_request("POST", f"/repos/{repo}/issues/{num}/comments", token, {
                "body": f"@{login} 只有本工单负责人或授权产品经理/技术支持代表可以执行该指令。"
            })
        return 0

    existing_labels = [str(lb["name"]) for lb in (issue.get("labels") or [])]

    if m_wontfix:
        reason = (m_wontfix.group(1) or "").strip()
        if not reason and len(body.splitlines()) > 1:
            reason = " ".join(l.strip() for l in body.splitlines()[1:] if l.strip())[:300]
        if len(reason) < 2:
            print(f"[WARN] #{num}: /wontfix missing reason")
            if not dry_run:
                gh_request("POST", f"/repos/{repo}/issues/{num}/comments", token, {
                    "body": f"@{login} 执行 `/wontfix` 请附上简短原因，例如：`/wontfix 原因：该型号无此认证计划`。"
                })
            return 0

        new_labels = [lb for lb in existing_labels if lb != "status:待处理"]
        if "status:wontfix" not in new_labels:
            new_labels.append("status:wontfix")

        print(f"[WONTFIX] #{num}: closing as not_planned")
        if dry_run:
            return 0
        ensure_label(repo, token, "status:wontfix", dry_run=False)
        gh_request("PATCH", f"/repos/{repo}/issues/{num}", token, {
            "state": "closed",
            "state_reason": "not_planned",
            "labels": new_labels,
        })
        gh_request("POST", f"/repos/{repo}/issues/{num}/comments", token, {
            "body": f"已按 @{login} 的确认标记为 **不予修改（wontfix）** 并关闭本工单。\n\n- **说明**：{reason}"
        })
        return 0

    if m_reopen:
        new_labels = [lb for lb in existing_labels if lb not in ("status:wontfix", "wontfix")]
        if "status:待处理" not in new_labels:
            new_labels.append("status:待处理")
        print(f"[REOPEN] #{num}: reopening issue")
        if dry_run:
            return 0
        ensure_label(repo, token, "status:待处理", dry_run=False)
        gh_request("PATCH", f"/repos/{repo}/issues/{num}", token, {
            "state": "open",
            "labels": new_labels,
        })
        gh_request("POST", f"/repos/{repo}/issues/{num}/comments", token, {
            "body": f"已按 @{login} 的指令重新打开本工单。"
        })
        return 0

    return 0


# ========== 主入口 ==========
def main() -> int:
    ap = argparse.ArgumentParser(description="Auto-triage GitHub Issues aligned with series:* labels.")
    ap.add_argument("--issue", type=int, help="单条 Issue 编号")
    ap.add_argument("--backfill", action="store_true", help="批量补标当前所有未分诊的 open issues")
    ap.add_argument("--force", action="store_true", help="强制重跑已分诊过的 Issue")
    ap.add_argument("--handle-comment", action="store_true", help="处理 GITHUB_EVENT_PATH 中的评论指令")
    ap.add_argument("--dry-run", action="store_true", help="仅打印计划结果，不修改 GitHub")
    args = ap.parse_args()

    repo = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO).strip() or DEFAULT_REPO
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token and not args.dry_run:
        print("[ERROR] GITHUB_TOKEN is required.", file=sys.stderr)
        return 1

    owners = load_owners()

    if args.handle_comment:
        return handle_comment_event(repo, token, owners, dry_run=args.dry_run)

    repo_series = fetch_repo_series(repo, token)
    products_catalog, lookup = load_catalog()
    print(f"[INFO] Loaded {len(repo_series)} repo series labels, {len(products_catalog)} catalog products.")

    if args.issue:
        code, issue = gh_request("GET", f"/repos/{repo}/issues/{args.issue}", token)
        if code != 200 or not isinstance(issue, dict):
            print(f"[ERROR] Failed to fetch issue #{args.issue}: HTTP {code}", file=sys.stderr)
            return 1
        triage_one(
            repo, token, issue, repo_series, products_catalog, lookup, owners,
            dry_run=args.dry_run, force=args.force,
        )
        return 0

    if args.backfill:
        page = 1
        total = 0
        while True:
            q = urllib.parse.urlencode({"state": "open", "per_page": 100, "page": page})
            code, items = gh_request("GET", f"/repos/{repo}/issues?{q}", token)
            if code != 200 or not isinstance(items, list):
                print(f"[ERROR] Failed to list open issues (page {page}): HTTP {code}", file=sys.stderr)
                return 1
            if not items:
                break
            for it in items:
                if "pull_request" in it:
                    continue
                total += 1
                triage_one(
                    repo, token, it, repo_series, products_catalog, lookup, owners,
                    dry_run=args.dry_run, force=args.force,
                )
            if len(items) < 100:
                break
            page += 1
        print(f"[DONE] Scanned {total} open issue(s).")
        return 0

    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
