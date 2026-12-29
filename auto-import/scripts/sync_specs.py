#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
规格文档自动同步：检测 docs/ 下变更的 Datasheets md，自动更新 WordPress 产品规格属性。

流程：
  1. git diff 检查变更的 Datasheets md 文件
  2. 从路径提取产品型号和语言
  3. WP API 搜索产品名 → 得到产品 ID
  4. parse_tables 提取规格属性
  5. upload_specs 更新 WooCommerce 属性

用法：
  python sync_specs.py                         # 自动检测变更
  python sync_specs.py --md-path docs/zh/CPE02/Datasheets/通用/CPE02规格书_V1.0.md  # 指定文件
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import html as _html
from html.parser import HTMLParser
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# 本地配置加载（优先环境变量，其次 config.json）
LOCAL_CONFIG = {}
_config_path = Path(__file__).resolve().parent / "config.json"
if _config_path.exists():
    try:
        LOCAL_CONFIG = json.loads(_config_path.read_text(encoding="utf-8"))
    except Exception:
        pass

# 项目路径
REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SPECS_PKG = REPO_ROOT / "auto-import" / "onboarding" / "specs-import"

# LLM 配置（用于 AI 审查产品匹配；兼容 DOC_LLM_* 与 LLM_*）
LLM_API_URL = os.environ.get("DOC_LLM_API_URL") or os.environ.get("LLM_API_URL") or LOCAL_CONFIG.get("llm", {}).get("api_url", "")
LLM_API_KEY = os.environ.get("DOC_LLM_API_KEY") or os.environ.get("LLM_API_KEY") or LOCAL_CONFIG.get("llm", {}).get("api_key", "")
LLM_MODEL = os.environ.get("DOC_LLM_MODEL") or os.environ.get("LLM_MODEL") or LOCAL_CONFIG.get("llm", {}).get("model", "deepseek-v4.1-flash")

# 站点配置（从环境变量或 config.json 读取）
_sites_config = LOCAL_CONFIG.get("sites", {})
SITES = {
    "zh": {
        "wp_url": os.environ.get("WP_ZH_URL", "") or _sites_config.get("zh", {}).get("wp_url", ""),
        "icon_url": os.environ.get("WP_ZH_ICON_URL", ""),
        "template_id": int((os.environ.get("WP_ZH_TEMPLATE_ID") or "0").strip() or "0"),
    },
    "en": {
        "wp_url": os.environ.get("WP_EN_URL", "") or _sites_config.get("en", {}).get("wp_url", ""),
        "icon_url": os.environ.get("WP_EN_ICON_URL", ""),
        "template_id": int((os.environ.get("WP_EN_TEMPLATE_ID") or "0").strip() or "0"),
    },
}

# Datasheets 目录名的中英文变体
DATASHEET_DIRS = {"datasheets", "specifications", "specs", "规格书"}

# Poweris API 配置（中英文站分开）
POWERIS_ZH_BASE = os.environ.get("POWERIS_ZH_BASE", "")
POWERIS_ZH_KEY = os.environ.get("POWERIS_ZH_KEY", "")
POWERIS_EN_BASE = os.environ.get("POWERIS_EN_BASE", "")
POWERIS_EN_KEY = os.environ.get("POWERIS_EN_KEY", "")

# 规格组白名单：按产品目录（docs/{lang}/{产品}/Datasheets）→ 语言，只上传
# 白名单内的属性组（组名精确匹配）。未列出的产品不受限。
# 空集合 = 该产品暂不上传任何规格（小星云/DeviceLive 是营销型云平台介绍，
# 许可证清单为 HTML 矩阵表，待解析支持后再加入白名单）。
SPEC_GROUP_WHITELIST = {
    "Device Manager": {
        "zh": {"核心参数速览", "设备管理", "设备监控", "系统管理"},
        "en": {"Device Management", "Device Monitoring", "System Management"},
    },
    "DeviceSupervisor Agent": {
        "zh": {"模块说明", "PLC 协议（40+）", "北向协议转换清单（10+）",
               "北向云服务清单", "QuickFunction API 参考", "内部 MQTT 消息总线",
               "数据点组态", "数据类型支持", "IG502（入门级工业网关）",
               "IG902（主流工业网关）", "IG532（高端工业网关）",
               "EC312（入门级边缘计算机）", "EC942（旗舰级边缘计算机）",
               "系统要求", "授权方式"},
        "en": {"Module Descriptions", "PLC Protocols (40+)",
               "Northbound Protocol Conversion List (10+)",
               "Northbound Cloud Service List", "Three Trigger Modes",
               "QuickFunction API Reference", "Internal MQTT Event Bus",
               "Tag Configuration", "Data Type Support", "Alarm Engine",
               "Storage Configuration", "IG502 (Entry-Level Industrial Gateway)",
               "IG902 (Mainstream Industrial Gateway)",
               "IG532 (High-End Industrial Gateway)",
               "EC312 (Entry-Level Edge Computer)",
               "EC942 (Flagship Edge Computer)", "System Requirements",
               "Licensing Models"},
    },
    "小星云管家": {"zh": {"许可证清单"}, "en": {"License List"}},
    "InCloudManager": {"zh": {"许可证清单"}, "en": {"License List"}},
    "DeviceLive": {"zh": {"核心参数速览", "许可证清单"}, "en": {"License List"}},
}

# 标准硬件/软件技术组名关键词（命中则免 AI 审查直接放行，既提速又绝不误杀）
SAFE_SPEC_GROUP_KW = (
    "硬件", "接口", "电源", "供电", "机械", "物理", "环境", "认证", "蜂窝", "无线", "网络",
    "路由", "vpn", "防火墙", "安全", "管理", "监控", "日志", "协议", "存储", "cpu", "内存",
    "串口", "以太网", "wi-fi", "wifi", "gnss", "gps", "蓝牙", "can", "i/o", "io", "射频",
    "许可证", "功能清单", "核心参数", "核心技术指标", "系统要求", "模块说明", "数据类型",
    "hardware", "interface", "power", "mechanical", "physical", "environment", "certification",
    "compliance", "cellular", "wireless", "network", "routing", "firewall", "security",
    "management", "monitoring", "protocol", "storage", "memory", "ethernet", "serial",
    "license", "licensing", "system requirement", "module description", "data type",
    "alarm", "tag configuration", "mqtt", "api", "sim", "access capacity",
)

# 明确非规格硬黑名单（演示流程 / 痛点故事 / 竞品对比 / 修订记录 / 服务支持）
HARD_DROP_GROUP_KW = (
    "故障排查", "安全可控", "运维挑战", "门店断网", "月度巡检", "新店开业",
    "平台价值与效率提升", "竞品对比", "修订记录", "版本历史", "服务与支持",
    "store outage", "monthly inspection", "new store rollout", "revision history",
    "services & support", "service & support", "competitor comparison",
    "zero-touch deployment and o&m features",
)

_EMOJI_RE = re.compile(r"[✅❌⭐🔥🚀💡⚡✔✘👍🎯📌🔹🔸]+")
_PRODUCT_CATALOG_CACHE = {}


def log(msg):
    print(f"[SYNC] {msg}", flush=True)


def decode_git_path(path: str) -> str:
    """解码 git 输出的八进制转义路径（如 \\351\\200\\236 → 通用）"""
    parts = re.split(r'(\\[0-9]{3})', path)
    result = []
    for part in parts:
        if part.startswith('\\') and len(part) == 4:
            result.append(bytes([int(part[1:], 8)]))
        else:
            result.append(part.encode('utf-8'))
    return b''.join(result).decode('utf-8')


def is_special_datasheet(file_path: str) -> bool:
    """判断路径是否位于 Datasheets/special/（含嵌套如 Datasheets/通用/special/）下。"""
    lower_parts = [seg.lower() for seg in str(file_path or "").replace("\\", "/").split("/") if seg]
    has_datasheet = any(seg in DATASHEET_DIRS or "datasheet" in seg for seg in lower_parts)
    return has_datasheet and ("special" in lower_parts)


def get_changed_datasheet_files() -> list:
    """从 git diff 获取变更的 Datasheets md 文件"""
    # 支持 push（GITHUB_EVENT_BEFORE..GITHUB_SHA）和本地默认 HEAD~1..HEAD
    before = os.environ.get("GITHUB_EVENT_BEFORE", "").strip()
    after = os.environ.get("GITHUB_SHA", "HEAD").strip() or "HEAD"

    if before and set(before) != {"0"}:
        cmd = ["git", "diff", "--name-only", "--diff-filter=ACMRT", before, after]
    else:
        cmd = ["git", "diff", "--name-only", "--diff-filter=ACMRT", "HEAD~1", "HEAD"]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        all_files = [decode_git_path(f.strip().strip('"')) for f in result.stdout.strip().split("\n") if f.strip()]
    except subprocess.CalledProcessError as e:
        if before and set(before) != {"0"}:
            log(f"git diff {before}..{after} 失败，回退到 HEAD~1..HEAD: {e}")
            result = subprocess.run(
                ["git", "diff", "--name-only", "--diff-filter=ACMRT", "HEAD~1", "HEAD"],
                capture_output=True, text=True, check=True,
            )
            all_files = [decode_git_path(f.strip().strip('"')) for f in result.stdout.strip().split("\n") if f.strip()]
        else:
            raise RuntimeError(f"git diff 失败: {e}") from e

    # 过滤：docs/{zh|en}/{Product}/Datasheets/**/*.md（排除 special/、img/imgs/images/、README.md）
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
        # 检查是否在 Datasheets 目录下，且排除 README.md 与图片目录副本
        if parts[3].lower() in DATASHEET_DIRS or "datasheet" in parts[3].lower():
            fname = parts[-1].lower()
            dir_segs = {seg.lower() for seg in parts[4:-1]}
            if fname.endswith(".md") and fname != "readme.md" and not (dir_segs & {"img", "imgs", "images"}):
                datasheet_files.append(f)

    return datasheet_files


def parse_path(file_path: str) -> dict:
    """从 md 路径提取产品型号、语言和子目录（兼容相对路径与绝对测试路径）
    例：docs/zh/CPE02/Datasheets/通用/CPE02规格书_V1.0.md
    → {'site': 'zh', 'product': 'CPE02', 'subdir': '通用', 'path': '...'}
    """
    parts = file_path.replace("\\", "/").split("/")
    docs_idx = -1
    for idx, seg in enumerate(parts):
        if seg == "docs" and idx + 2 < len(parts) and parts[idx + 1] in ("zh", "en"):
            docs_idx = idx
            break
    if docs_idx < 0:
        return None
    rel = parts[docs_idx:]
    if len(rel) < 4:
        return None

    site = rel[1]
    product = rel[2]
    subdir = rel[4] if len(rel) >= 6 else (rel[4] if len(rel) == 5 and not rel[4].lower().endswith(".md") else "")
    return {
        "site": site,
        "product": product,
        "subdir": subdir,
        "path": file_path,
        "repo_path": "/".join(rel),
    }


def basic_auth(username: str, password: str) -> str:
    return "Basic " + base64.b64encode(f"{username}:{password}".encode()).decode()


def ai_review_match(product_name: str, candidates: list, md_content: str = None) -> dict:
    """用 LLM 审查多个候选产品，返回最匹配的 {id, name}"""
    if not LLM_API_URL or not LLM_API_KEY:
        log("LLM API 未配置，跳过 AI 审查")
        return None

    # 构建候选列表（简化格式）
    candidate_lines = []
    for c in candidates:
        candidate_lines.append(f"ID={c['id']} name={c['name']}")
    candidate_list = ", ".join(candidate_lines)

    # 如果有 md 内容，传给 AI 参考
    content_hint = ""
    if md_content:
        # 取前 500 字符作为提示
        content_hint = f"\n文档前500字：{md_content[:500]}"

    prompt = f"""文档路径里的产品型号是 "{product_name}"，但文档内容里的产品型号可能不同。
请根据候选列表和文档内容，判断文档实际对应哪个产品。只返回数字ID，不匹配返回0。
候选：{candidate_list}{content_hint}
答案："""

    try:
        headers = {
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": LLM_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 500,
        }
        r = requests.post(LLM_API_URL, json=payload, headers=headers, timeout=30)
        if r.status_code != 200:
            log(f"LLM API 失败: HTTP {r.status_code}")
            return None

        result = r.json()
        text = result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

        # 提取数字
        match = re.search(r"\d+", text)
        if match:
            selected_id = int(match.group())
            if selected_id == 0:
                log(f"AI 审查：无匹配产品")
                return None
            for c in candidates:
                if c["id"] == selected_id:
                    log(f"AI 审查：选择 {c['name']} (ID={selected_id})")
                    return c
            log(f"AI 审查：返回 ID {selected_id} 不在候选列表中")
            return None

        log(f"AI 审查：无法解析返回值: {text}")
        return None

    except Exception as e:
        log(f"AI 审查异常: {e}")
        return None


def ai_extract_product_models(md_content: str) -> list:
    """让 LLM 从 md 内容分析出产品型号列表"""
    if not LLM_API_URL or not LLM_API_KEY:
        return []

    prompt = f"""从下面的规格书内容中，提取所有出现的产品型号/产品名称。
只返回型号列表，每行一个，不要其他内容。
例如：
EC300
EC312
EC5000

规格书内容：
{md_content[:3000]}"""

    try:
        headers = {
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": LLM_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 200,
        }
        r = requests.post(LLM_API_URL, json=payload, headers=headers, timeout=30)
        if r.status_code != 200:
            return []

        result = r.json()
        text = result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

        # 每行一个型号
        models = [line.strip() for line in text.split("\n") if line.strip()]
        return models

    except Exception as e:
        log(f"AI 提取型号异常: {e}")
        return []


def find_product_via_poweris(dir_name: str, subdir: str = "", lang: str = "en") -> str:
    """通过 poweris ext-mapping API 查询文档目录名对应的网站产品名。

    中英文站用不同的 poweris API 地址和凭证。
    如果返回多个产品名（如 VG814 → [VG814-Rail, VG814-Road]），
    用子目录名匹配：subdir=Rail 匹配 VG814-Rail（不区分大小写）。
    """
    if lang == "zh":
        api_base, api_key = POWERIS_ZH_BASE, POWERIS_ZH_KEY
    else:
        api_base, api_key = POWERIS_EN_BASE, POWERIS_EN_KEY

    if not api_base or not api_key:
        log(f"警告：poweris {lang} API 未配置")
        return None

    try:
        headers = {"x-api-key": api_key}
        r = requests.get(
            f"{api_base}/api/plm/product/series/ext-mapping/names",
            params={"platform": "website", "name": dir_name},
            headers=headers, timeout=10,
        )
        if r.status_code != 200:
            return None

        data = r.json()
        result = data.get("result", [])
        if not result or not isinstance(result, list):
            return None

        if len(result) == 1:
            website_name = result[0]
            log(f"poweris 映射: {dir_name} → {website_name}")
            return website_name

        # 多个映射 → 用子目录名匹配
        if subdir:
            subdir_lower = subdir.lower()
            for name in result:
                if subdir_lower in name.lower():
                    log(f"poweris 映射(按子目录): {dir_name}/{subdir} → {name}")
                    return name

        log(f"poweris 返回 {len(result)} 个映射但无法确定: {result}")
        return None
    except Exception as e:
        log(f"poweris API 异常: {e}")
        return None


def _get_wp_auth_and_url(site: str):
    wp_url = (SITES[site].get("wp_url", "") or ("https://www.inhand.com.cn" if site == "zh" else "https://www.inhand.com/en")).rstrip("/")
    env_pw_map = {"zh": "WP_ZH_APP_PASSWORD", "en": "WP_EN_APP_PASSWORD"}
    pw = (
        os.environ.get(env_pw_map[site], "")
        or os.environ.get("WP_APP_PASSWORD", "")
        or _sites_config.get(site, {}).get("wp_app_password", "")
    ).strip()
    wp_user = (
        os.environ.get(f"WP_{site.upper()}_USER", "")
        or os.environ.get("WP_USER", "")
        or _sites_config.get(site, {}).get("wp_user", "")
        or "admin"
    ).strip()
    return wp_url, wp_user, pw


def _norm_prod_name(s: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", (s or "").lower())


def _get_all_wp_products(site: str) -> list:
    """一次性拉取并缓存站点产品标题列表（绝不走正文全文搜索）。"""
    if site in _PRODUCT_CATALOG_CACHE:
        return _PRODUCT_CATALOG_CACHE[site]
    wp_url, wp_user, pw = _get_wp_auth_and_url(site)
    if not wp_url or not pw:
        return []
    headers = {"Authorization": basic_auth(wp_user, pw), "Accept": "application/json"}
    items = []
    page = 1
    while True:
        r = requests.get(
            f"{wp_url}/wp-json/wp/v2/product",
            headers=headers,
            params={"per_page": 100, "page": page, "status": "publish,draft,private", "_fields": "id,title,slug,status"},
            timeout=30,
        )
        if r.status_code == 400 and page > 1:
            break
        if r.status_code != 200:
            raise RuntimeError(
                f"拉取 WP 产品列表失败 ({site}) HTTP {r.status_code}: {r.text[:200]}"
            )
        batch = r.json()
        if not batch:
            break
        for p in batch:
            items.append({
                "id": p["id"],
                "name": _html.unescape((p.get("title") or {}).get("rendered", "")).strip(),
                "slug": p.get("slug", ""),
                "status": p.get("status", ""),
            })
        total_pages = int(r.headers.get("X-WP-TotalPages", "1") or "1")
        if page >= total_pages:
            break
        page += 1
    _PRODUCT_CATALOG_CACHE[site] = items
    return items


def _pick_more_specific_subproduct(base_name: str, candidates: list, file_path: str, md_content: str = ""):
    """同目录多子产品消歧（如 VG710 目录下的 VG710-H_Datasheet.md → VG710-H）。

    仅当文件名本身以完整词边界明确包含某个子产品名时才命中，绝不依赖正文提及，
    避免不同型号（如 CR202 vs CR202-Lite）因正文提及而串页。
    """
    fname = os.path.basename(file_path or "")
    if not fname:
        return None
    base_norm = _norm_prod_name(base_name)
    specifics = [
        c for c in candidates
        if c.get("status") == "publish"
        and _norm_prod_name(c["name"]).startswith(base_norm)
        and _norm_prod_name(c["name"]) != base_norm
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


def resolve_explicit_product_mapping(product_name: str, subdir: str = "", file_path: str = "") -> str | None:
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


def find_product_by_name(product_name: str, site: str, md_content: str = None, subdir: str = "", file_path: str = "") -> dict:
    """定位官网产品，返回 {id, name} 或 None。

    严格精确匹配策略（不做模糊/AI 选品，避免串页）：
      0. 显式子型号路径映射（如 VG710 4G/5G/M12 → VG710 / VG710-H / VG710-M）→ 精确匹配
      1. Poweris ext-mapping 明确映射 → 精确匹配 WP 产品名/slug
      2. 非通用子目录 {product}-{subdir} → 精确匹配 WP 产品名/slug
      3. 目录名 {product} 本身（含文件名明确指向同系列子型号，以及中文 IS* 交换机 -S 回退）→ 精确匹配
      4. 以上均未匹配到 → 返回 None 并记录日志，绝不跨型号写入。
    """
    explicit_name = resolve_explicit_product_mapping(product_name, subdir=subdir, file_path=file_path)
    if explicit_name:
        log(f"显式子型号映射: {product_name}/{subdir or '-'} → {explicit_name}")
        return search_wp_product(explicit_name, site, md_content=md_content, file_path=file_path, from_poweris=True)

    website_name = find_product_via_poweris(product_name, subdir, lang=site)
    if website_name:
        log(f"poweris 映射成功: {product_name} → {website_name}")
        product = search_wp_product(website_name, site, md_content=md_content, file_path=file_path, from_poweris=True)
        if product:
            return product
        log(f"poweris 映射到 {website_name}，但 WP 无精确匹配，尝试目录名精确回退...")

    if subdir and subdir.lower() not in ("general", "通用", "specifications", "specs", "special"):
        sub_prod = search_wp_product(f"{product_name}-{subdir}", site, md_content=md_content, file_path=file_path)
        if sub_prod:
            return sub_prod

    product = search_wp_product(product_name, site, md_content=md_content, file_path=file_path)
    if product:
        return product

    # 中文交换机目录常见 -S 后缀（如 ISM8028U-S → ISM8028U），仅限中文站 IS* 交换机精确回退
    if site == "zh" and re.match(r"^IS[A-Z]\d", product_name, flags=re.IGNORECASE) and product_name.upper().endswith("-S"):
        return search_wp_product(product_name[:-2], site, md_content=md_content, file_path=file_path)

    return None


def search_wp_product(product_name: str, site: str, md_content: str = None, file_path: str = "", from_poweris: bool = False) -> dict:
    """在已缓存的 WP 产品列表中仅执行精确匹配（不启用模糊/AI 兜底）。"""
    catalog = _get_all_wp_products(site)
    if not catalog:
        return None
    q_norm = _norm_prod_name(product_name)
    if not q_norm:
        return None

    hits = [
        p for p in catalog
        if q_norm == _norm_prod_name(p["name"])
        or q_norm == _norm_prod_name(p["slug"])
        or q_norm in _norm_prod_name(p["name"])
        or q_norm in _norm_prod_name(p["slug"])
    ]
    if not hits:
        log(f"产品列表中无匹配: {product_name}")
        return None

    if not from_poweris and len(hits) > 1:
        sub_hit = _pick_more_specific_subproduct(product_name, hits, file_path)
        if sub_hit:
            return {"id": sub_hit["id"], "name": sub_hit["name"]}

    exact = [p for p in hits if _norm_prod_name(p["name"]) == q_norm or _norm_prod_name(p["slug"]) == q_norm]
    if len(exact) == 1:
        return {"id": exact[0]["id"], "name": exact[0]["name"]}
    pub_exact = [p for p in exact if p.get("status") == "publish"]
    if len(pub_exact) == 1:
        return {"id": pub_exact[0]["id"], "name": pub_exact[0]["name"]}
    if len(pub_exact) > 1 or len(exact) > 1:
        dup_names = [f"{p['name']}(ID={p['id']},{p.get('status')})" for p in (pub_exact or exact)[:5]]
        log(f"跳过: '{product_name}' 命中多个同名 WP 产品 {dup_names}，无法唯一确定")
        return None

    near_names = [p["name"] for p in hits if p.get("status") == "publish"][:5] or [p["name"] for p in hits[:5]]
    log(f"跳过: 官网无精确匹配产品 '{product_name}'（相近候选: {near_names}，已禁用模糊/AI 选品）")
    return None


def _find_nearest_heading(lines: list, table_start_idx: int) -> str:
    """向上回溯最近的 Markdown 标题，去掉编号前缀与 HTML 标签，用于匹配 attr['name']。"""
    for k in range(table_start_idx - 1, max(-1, table_start_idx - 15), -1):
        s = lines[k].strip()
        if not s:
            continue
        m = re.match(r"^#{1,6}\s+(.+?)\s*$", s)
        if m:
            title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            title = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", title).strip()
            return title
        # 如果遇到另一张表格，停止回溯
        if s.startswith("|"):
            break
    return ""


def _fix_grouped_3col_md_tables(content: str, attrs: list) -> list:
    """修复 3 列分组型 Markdown 表格（如 | 类别 | 功能 | 说明 | 且第 1 列留空表示沿用上一类别）。
    防止 batch_extract 把第 1 列当 key、第 2 列当 value 导致列错位与同名功能覆盖。
    """
    lines = content.split("\n")
    cat_keywords = ("类别", "模块", "分类", "功能模块", "category", "module")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("|") and i + 1 < len(lines) and set(lines[i + 1].strip()) <= set("|-: "):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(header) == 3 and any(kw in header[0].lower() for kw in cat_keywords):
                # 收集表格所有行
                rows = []
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                    if len(cells) >= 3:
                        rows.append(cells[:3])
                    j += 1
                # 存在空第 1 列续行，确认是分组型 3 列表格
                if rows and any(r[0] == "" for r in rows):
                    tbl_title = _find_nearest_heading(lines, i)
                    options = []
                    opt_values = {}
                    cur_cat = ""
                    for c0, c1, c2 in rows:
                        if c0:
                            cur_cat = _clean_text(c0)
                        feat = _clean_text(c1)
                        desc = _clean_text(c2)
                        if not feat or not desc:
                            continue
                        opt_name = f"{cur_cat} - {feat}" if (cur_cat and cur_cat != feat) else feat
                        if opt_name not in opt_values:
                            options.append(opt_name)
                            opt_values[opt_name] = desc
                    if options and tbl_title:
                        for attr in attrs:
                            if attr.get("name", "").strip() == tbl_title:
                                attr["options"] = options
                                attr["optionValues"] = opt_values
                                break
                i = j
                continue
        i += 1
    return attrs


def _merge_multicolumn_values(content: str, attrs: list, lang: str = "zh") -> list:
    """后处理：检测多列表格（如 功能|基础版|高级版 或 协议|轮询周期|标签数|CPU），
    仅融合到当前表格所属的 attr['optionValues']，避免跨组同名选项相互覆盖。
    """
    lines = content.split("\n")
    cat_keywords = ("类别", "模块", "分类", "功能模块", "category", "module")
    i = 0
    while i < len(lines):
        line = lines[i]
        # 找 markdown 表格头
        if line.strip().startswith("|") and i + 1 < len(lines) and set(lines[i + 1].strip()) <= set("|-: "):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            # 3 列以上才需要融合（第 1 列是参数名，第 2 列起是值）
            if len(header) >= 3:
                tbl_title = _find_nearest_heading(lines, i)
                # 跳过由 _fix_grouped_3col_md_tables 专门处理的分组型 3 列表格
                is_grouped_3col = (len(header) == 3 and any(kw in header[0].lower() for kw in cat_keywords))
                col_names = header[1:]  # 值列的名称（如 基础版, 高级版）
                # 精准定位当前表格对应的属性组（按标题匹配），找不到时才回退全量
                target_attrs = [a for a in attrs if tbl_title and a.get("name", "").strip() == tbl_title]
                if not target_attrs and not tbl_title:
                    target_attrs = attrs

                j = i + 2
                row_acc = {}  # opt_name -> list[merged_val]（支持同表同名多行，如 Modbus TCP 1s & 10s）
                has_blank_col0 = False
                while j < len(lines) and lines[j].strip().startswith("|"):
                    cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                    if len(cells) >= 2:
                        if cells[0] == "":
                            has_blank_col0 = True
                        else:
                            opt_name = cells[0]
                            values = cells[1:]
                            unique_vals = set(values)
                            if len(unique_vals) == 1:
                                merged_val = f"{' & '.join(col_names)}：{values[0]}"
                            else:
                                merged_val = "　".join(
                                    f"{col}：{val}" for col, val in zip(col_names, values)
                                )
                            row_acc.setdefault(opt_name, []).append(merged_val)
                    j += 1

                if not (is_grouped_3col and has_blank_col0):
                    for opt_name, vals_list in row_acc.items():
                        final_val = "；".join(vals_list)
                        for attr in target_attrs:
                            if opt_name in attr.get("optionValues", {}):
                                attr["optionValues"][opt_name] = final_val
                i = j
            else:
                i += 1
        else:
            i += 1
    return attrs


class _RowspanHTMLTableParser(HTMLParser):
    """将 HTML <table> 确定性展开为规整二维矩阵（完整处理 rowspan / colspan，零幻觉）。"""

    def __init__(self):
        super().__init__()
        self.tables = []
        self._in_table = 0
        self._in_tr = False
        self._in_cell = False
        self._cur_rows = []
        self._cur_row = []
        self._cur_cell_buf = []
        self._cur_span = (1, 1)

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        ad = dict(attrs)
        if t == "table":
            if self._in_table == 0:
                self._cur_rows = []
            self._in_table += 1
        elif t == "tr" and self._in_table == 1:
            self._in_tr = True
            self._cur_row = []
        elif t in ("td", "th") and self._in_tr:
            self._in_cell = True
            self._cur_cell_buf = []
            try:
                rs = max(1, int(ad.get("rowspan") or 1))
            except ValueError:
                rs = 1
            try:
                cs = max(1, int(ad.get("colspan") or 1))
            except ValueError:
                cs = 1
            self._cur_span = (rs, cs)
        elif t == "br" and self._in_cell:
            self._cur_cell_buf.append(" ")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("td", "th") and self._in_cell:
            text = _html.unescape("".join(self._cur_cell_buf))
            text = re.sub(r"\s+", " ", text).strip()
            self._cur_row.append((text, self._cur_span[0], self._cur_span[1]))
            self._in_cell = False
        elif t == "tr" and self._in_tr:
            if self._cur_row:
                self._cur_rows.append(self._cur_row)
            self._in_tr = False
        elif t == "table" and self._in_table > 0:
            self._in_table -= 1
            if self._in_table == 0 and self._cur_rows:
                self.tables.append(self._expand_grid(self._cur_rows))

    def handle_data(self, data):
        if self._in_cell:
            self._cur_cell_buf.append(data)

    @staticmethod
    def _expand_grid(raw_rows: list) -> list:
        grid = []
        occupied = {}  # (r, c) -> text
        for r_idx, row in enumerate(raw_rows):
            c_idx = 0
            out_row = []
            for text, rs, cs in row:
                while (r_idx, c_idx) in occupied:
                    out_row.append(occupied.pop((r_idx, c_idx)))
                    c_idx += 1
                for dc in range(cs):
                    out_row.append(text)
                    for dr in range(1, rs):
                        occupied[(r_idx + dr, c_idx + dc)] = text
                c_idx += cs
            while (r_idx, c_idx) in occupied:
                out_row.append(occupied.pop((r_idx, c_idx)))
                c_idx += 1
            grid.append(out_row)
        max_c = max((len(r) for r in grid), default=0)
        return [r + [""] * (max_c - len(r)) for r in grid]


def _clean_text(s: str) -> str:
    s = _html.unescape(str(s or ""))
    s = s.replace("**", "").replace("__", "")
    s = _EMOJI_RE.sub("", s)
    return re.sub(r"[ \t\r\n]+", " ", s).strip()


def _clean_spec_attrs(attrs: list) -> list:
    """确定性清洗属性组名、属性名与属性值：还原 &amp;、去掉 ** 与无意义 emoji。"""
    cleaned = []
    for a in attrs:
        gname = _clean_text(a.get("name", ""))
        old_vals = a.get("optionValues") or {}
        new_opts = []
        new_vals = {}
        seen = set()
        for opt in a.get("options") or []:
            c_opt = _clean_text(opt)
            if not c_opt or c_opt in seen:
                continue
            seen.add(c_opt)
            new_opts.append(c_opt)
            raw_v = old_vals.get(opt, old_vals.get(c_opt, ""))
            new_vals[c_opt] = _clean_text(raw_v)
        if gname and new_opts:
            item = dict(a)
            item["name"] = gname
            item["options"] = new_opts
            item["optionValues"] = new_vals
            cleaned.append(item)
    return cleaned


def _norm_license_symbol(val: str) -> str:
    v = _clean_text(val)
    if v in ("√", "✔", "Yes", "yes", "Y", "●"):
        return "✓"
    if v in ("×", "✘", "No", "no", "N", "-", "—", ""):
        return "✗"
    return v


def _strip_product_prefix(ver_name: str, product_name: str) -> str:
    """把 '小星云管家基础版' 简化为 '基础版'，'InCloud Manager Essential' 简化为 'Essential'，与线上格式一致。"""
    v = _clean_text(ver_name)
    for pref in (product_name, "小星云管家", "InCloud Manager", "InCloudManager", "DeviceLive", "白鹰能源管家", "Eagle Energy Manager"):
        if pref and v.lower().startswith(pref.lower()) and len(v) > len(pref) + 1:
            v = v[len(pref):].strip(" -—:：")
            break
    return v or _clean_text(ver_name)


def _extract_html_license_groups(content: str, lang: str, product_name: str) -> list:
    """专门扫描文档里的 HTML 许可证/功能矩阵表（支持 rowspan/colspan 展开），转成线上标准格式。"""
    lines = content.splitlines()
    # 按标题切段，找出标题含 许可证 / License 的章节
    headings = []
    for i, ln in enumerate(lines):
        m = re.match(r"^(#{1,4})\s+(.+?)\s*$", ln)
        if m:
            clean_h = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            headings.append((i, len(m.group(1)), clean_h))

    groups = []
    for pos, (start_i, lvl, title) in enumerate(headings):
        tl = title.lower()
        if not ("许可证" in tl or "license" in tl):
            continue
        end_i = len(lines)
        for nxt_i, nxt_lvl, _ in headings[pos + 1:]:
            if nxt_lvl <= lvl:
                end_i = nxt_i
                break
        sec = "\n".join(lines[start_i:end_i])
        if "<table" not in sec.lower():
            continue

        parser = _RowspanHTMLTableParser()
        parser.feed(sec)
        for grid in parser.tables:
            if len(grid) < 3 or len(grid[0]) < 3:
                continue
            headers = [_clean_text(h) for h in grid[0]]
            # 判断是否为 4+ 列矩阵（模块 | 功能 | 版本1 | 版本2...）或 3 列（功能 | 版本1 | 版本2）
            is_4col = len(headers) >= 4
            ver_cols = headers[2:] if is_4col else headers[1:]
            ver_labels = [_strip_product_prefix(v, product_name) for v in ver_cols]

            options = []
            opt_values = {}
            for row in grid[1:]:
                if all(not _clean_text(c) for c in row):
                    continue
                if is_4col:
                    mod = _clean_text(row[0])
                    feat = _clean_text(row[1])
                    if not feat or feat == headers[1]:
                        continue
                    opt_name = f"{mod} - {feat}" if (mod and mod != feat) else feat
                    vals = [_norm_license_symbol(c) for c in row[2:2 + len(ver_labels)]]
                else:
                    feat = _clean_text(row[0])
                    if not feat or feat == headers[0]:
                        continue
                    opt_name = feat
                    vals = [_norm_license_symbol(c) for c in row[1:1 + len(ver_labels)]]

                if opt_name in opt_values:
                    continue
                options.append(opt_name)
                opt_values[opt_name] = "\u3000".join(f"{vl}：{vv}" for vl, vv in zip(ver_labels, vals))

            if options:
                gname = "许可证清单" if lang == "zh" else "License List"
                groups.append({
                    "name": gname,
                    "slug": "license-list",
                    "options": options,
                    "optionValues": opt_values,
                    "visible": True,
                    "variation": False,
                    "position": 99,
                })
                log(f"HTML 许可证矩阵展开成功: {gname} ({len(options)} 项)")
    return groups


def ai_review_spec_groups(attrs: list, product_name: str, lang: str) -> list:
    """DeepSeek 逐组语义审查关卡（1 篇文档打包 1 次调用，传完整键值对）。
    标准硬件技术组直接免审；硬黑名单直接拦截；非常规组由 AI 判 KEEP / DROP。
    """
    if not attrs:
        return []

    kept = []
    to_review = []
    for a in attrs:
        gname = a.get("name", "")
        gl = gname.lower()
        if any(hk in gl for hk in HARD_DROP_GROUP_KW):
            log(f"硬黑名单拦截非规格组: [{gname}]")
            continue
        if any(sk in gl for sk in SAFE_SPEC_GROUP_KW):
            kept.append(a)
            continue
        to_review.append(a)

    if not to_review:
        return kept
    if not LLM_API_URL or not LLM_API_KEY:
        log(f"未配置 LLM_API_KEY，保留 {len(to_review)} 个非常规组")
        return kept + to_review

    brief = []
    for idx, a in enumerate(to_review):
        opts = a.get("options") or []
        vals = a.get("optionValues") or {}
        samples = [f"{o}: {vals.get(o, '')}" for o in opts[:5]]
        brief.append({"idx": idx, "group_name": a.get("name", ""), "total_items": len(opts), "samples": samples})

    sys_prompt = (
        "你是映翰通官网产品规格页审核专家。请对以下候选属性组逐一判断应 KEEP 还是 DROP：\n"
        "- KEEP（保留）：产品硬件/软件技术规格、接口能力、功能/许可证清单、以及硬件产品的核心特性/优点/亮点/创新点（官网允许展示规格参数和部分硬件优点）。\n"
        "- DROP（拦截）：模拟演示流程（如故障排查步骤、门店断网、月度巡检）、运维痛点/场景故事、竞品对比、文档修订记录、服务与支持联系方式、纯订购型号编码表。\n"
        '仅返回严格 JSON: {"decisions":[{"idx":0,"action":"KEEP|DROP","reason":"15字内中文原因"}]}'
    )
    usr_prompt = json.dumps({"product": product_name, "lang": lang, "groups": brief}, ensure_ascii=False)
    try:
        r = requests.post(
            LLM_API_URL,
            headers={"Authorization": f"Bearer {LLM_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": LLM_MODEL,
                "temperature": 0.0,
                "enable_thinking": False,
                "max_tokens": 1000,
                "messages": [
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": usr_prompt},
                ],
            },
            timeout=45,
        )
        if r.status_code != 200:
            log(f"AI 规格组审查 HTTP {r.status_code}，默认保留非常规组")
            return kept + to_review
        txt = (r.json().get("choices") or [{}])[0].get("message", {}).get("content", "").strip()
        m = re.search(r"\{[\s\S]*\}", txt)
        decisions = json.loads(m.group(0)).get("decisions", []) if m else []
        dec_map = {int(d["idx"]): d for d in decisions if "idx" in d}
        for idx, a in enumerate(to_review):
            d = dec_map.get(idx)
            if d and str(d.get("action", "")).upper() == "DROP":
                log(f"AI 审查拦截非规格组: [{a['name']}] - {d.get('reason', '')}")
            else:
                kept.append(a)
        return kept
    except Exception as e:
        log(f"AI 规格组审查异常({e})，默认保留非常规组")
        return kept + to_review


def _extract_whitelisted_md_groups(content: str, missing_names: set) -> list:
    """当白名单明确要求某个章节（如『核心参数速览』），但 batch_extract.is_spec_table 启发式漏抽时，直接按标题精准补抽该节 Markdown 表。"""
    if not missing_names:
        return []
    lines = content.splitlines()
    headings = []
    for i, ln in enumerate(lines):
        m = re.match(r"^(#{1,4})\s+(.+?)\s*$", ln)
        if m:
            clean_h = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            clean_h = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", clean_h).strip()
            headings.append((i, len(m.group(1)), clean_h))

    extra = []
    for pos, (start_i, lvl, title) in enumerate(headings):
        if title not in missing_names:
            continue
        end_i = len(lines)
        for nxt_i, nxt_lvl, _ in headings[pos + 1:]:
            if nxt_lvl <= lvl:
                end_i = nxt_i
                break
        sec_lines = lines[start_i + 1:end_i]
        # 找第一张 2 列 Markdown 表格
        options = []
        opt_values = {}
        i = 0
        while i < len(sec_lines):
            ln = sec_lines[i].strip()
            if ln.startswith("|") and i + 1 < len(sec_lines) and set(sec_lines[i + 1].strip()) <= set("|-: "):
                j = i + 2
                while j < len(sec_lines) and sec_lines[j].strip().startswith("|"):
                    cells = [c.strip() for c in sec_lines[j].strip().strip("|").split("|")]
                    if len(cells) >= 2:
                        k = _clean_text(cells[0])
                        # 将 [text](url) 转为 text
                        v_raw = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[1])
                        v = _clean_text(v_raw)
                        if k and k not in opt_values:
                            options.append(k)
                            opt_values[k] = v
                    j += 1
                break
            i += 1
        if options:
            slug = (
                "core-params"
                if title == "核心参数速览"
                else f"spec-{hashlib.md5(title.encode('utf-8')).hexdigest()[:10]}"
            )
            extra.append({
                "name": title,
                "slug": slug,
                "options": options,
                "optionValues": opt_values,
                "visible": True,
                "variation": False,
                "position": 0,
            })
            log(f"白名单章节精准补抽成功: {title} ({len(options)} 项)")
    return extra


def extract_specs(md_path: str, enable_ai_review: bool = True) -> list:
    """从 md 文件提取规格属性（含 HTML rowspan 许可证矩阵展开 + 格式清洗 + 白名单/AI 审查）"""
    file_path = Path(md_path)
    if not file_path.exists():
        log(f"文件不存在: {md_path}")
        return []

    content = file_path.read_text(encoding="utf-8", errors="replace")
    info = parse_path(md_path.replace("\\", "/"))
    lang = info["site"] if info else ("zh" if "/zh/" in md_path.replace("\\", "/") else "en")
    prod_name = info["product"] if info else ""

    # 动态导入 batch_extract
    if str(SPECS_PKG) not in sys.path:
        sys.path.insert(0, str(SPECS_PKG))
    from batch_extract import parse_tables

    raw_attrs = parse_tables(content)
    log(f"提取到 {len(raw_attrs)} 个规格属性组（原始）")

    # 合并相同 slug 的属性组
    merged = {}
    for a in raw_attrs:
        slug = a["slug"]
        if slug in merged:
            existing = merged[slug]
            for opt in a.get("options", []):
                if opt not in existing["options"]:
                    existing["options"].append(opt)
            existing["optionValues"].update(a.get("optionValues", {}))
        else:
            merged[slug] = {
                "name": a.get("name", ""),
                "slug": slug,
                "options": list(a.get("options", [])),
                "optionValues": dict(a.get("optionValues", {})),
                "visible": a.get("visible", True),
                "variation": a.get("variation", False),
                "position": a.get("position", 0),
            }

    # 补充解析 HTML 许可证矩阵表（解决有 MD 表时跳过 HTML 表 + rowspan 错位问题）
    html_lic = _extract_html_license_groups(content, lang=lang, product_name=prod_name)
    for lg in html_lic:
        merged[lg["slug"]] = lg

    result = list(merged.values())

    # 后处理：分组型 3 列 Markdown 表格展开（如 白鹰能源管家 功能清单） + 多列表格按组融合
    result = _fix_grouped_3col_md_tables(content, result)
    result = _merge_multicolumn_values(content, result, lang=lang)
    # 确定性格式清洗（&amp; / ** / emoji）
    result = _clean_spec_attrs(result)
    log(f"合并清洗后 {len(result)} 个规格属性组")

    # 规格组白名单过滤（已人工锁定白名单的云服务优先按白名单保留；若白名单章节被 is_spec_table 漏抽则自动补抽）
    has_whitelist = False
    if info:
        allowed = SPEC_GROUP_WHITELIST.get(info["product"], {}).get(info["site"])
        if allowed is not None:
            has_whitelist = True
            existing_names = {a.get("name") for a in result}
            missing = set(allowed) - existing_names
            if missing:
                result.extend(_extract_whitelisted_md_groups(content, missing))
            kept = [a for a in result if a.get("name") in allowed]
            if len(kept) != len(result):
                log(f"白名单过滤: {info['product']}/{info['site']} {len(result)} -> {len(kept)} 组")
            result = kept

    # 非白名单产品走硬黑名单 + DeepSeek 逐组语义审查关卡
    if enable_ai_review and not has_whitelist:
        result = ai_review_spec_groups(result, product_name=prod_name, lang=lang)

    return result


def get_existing_specs(product_id: int, site: str) -> dict:
    """获取产品现有规格属性，返回 {"groups": {slug: {name, options}},
    "values": {slug: {option_name: desc}}}。values 来自 _attr_desc_ meta。

    读取失败（未配置凭据、HTTP 非 200、网络异常）直接抛 RuntimeError 熔断，
    绝不返回空字典以免绕过 >50% 属性组骤降保护。
    """
    wp_url, wp_user, pw = _get_wp_auth_and_url(site)
    if not wp_url or not pw:
        raise RuntimeError(f"WP 凭据未配置，无法读取线上规格 (product_id={product_id}, site={site})")

    auth = basic_auth(wp_user, pw)

    try:
        r = requests.get(
            f"{wp_url}/wp-json/wc/v3/products/{product_id}",
            headers={"Authorization": auth, "Accept": "application/json"},
            timeout=30,
        )
    except Exception as e:
        raise RuntimeError(
            f"读取线上现有规格异常 (product_id={product_id}, site={site}): {e}"
        ) from e

    if r.status_code != 200:
        raise RuntimeError(
            f"读取线上现有规格失败 HTTP {r.status_code} (product_id={product_id}, site={site})，中止写入以免绕过熔断保护"
        )

    try:
        product = r.json()
    except Exception as e:
        raise RuntimeError(
            f"解析线上现有规格响应失败 (product_id={product_id}, site={site}): {e}"
        ) from e

    attrs = product.get("attributes", [])

    # 构建属性字典 {slug: {name, options, id}}
    existing = {}
    for a in attrs:
        existing[normalize_slug(a["slug"])] = {
            "name": a["name"],
            "options": sorted(a.get("options", [])),
            "id": a["id"],
        }

    # 拉取 _attr_desc_ meta（slug -> {term_id: 描述}），再按 term id 反查名称
    meta_desc = {}
    for m in product.get("meta_data", []):
        key = m.get("key", "")
        if key.startswith("_attr_desc_"):
            rest = key[len("_attr_desc_"):]
            slug_raw, _, term_id = rest.rpartition("_")
            meta_desc.setdefault(normalize_slug(slug_raw), {})[term_id] = m.get("value", "") or ""

    values = {}
    for slug, term_descs in meta_desc.items():
        attr_id = existing.get(slug, {}).get("id")
        if attr_id is None:
            continue
        try:
            id2name = {}
            page = 1
            while True:  # terms 可能超 100，需翻页
                tr = requests.get(
                    f"{wp_url}/wp-json/wc/v3/products/attributes/{attr_id}/terms",
                    params={"per_page": 100, "page": page},
                    headers={"Authorization": auth, "Accept": "application/json"},
                    timeout=30,
                )
                if tr.status_code != 200:
                    log(f"警告: 读取属性 terms 失败 HTTP {tr.status_code} (attr_id={attr_id}, page={page})")
                    break
                batch = tr.json()
                if not batch:
                    break
                for t in batch:
                    id2name[str(t["id"])] = t["name"]
                if len(batch) < 100:
                    break
                page += 1
            values[slug] = {id2name.get(tid, tid): v for tid, v in term_descs.items()}
        except Exception as e:
            log(f"警告: 读取属性 terms 异常 (attr_id={attr_id}): {e}")
            continue

    return {"groups": existing, "values": values}


def normalize_slug(slug: str) -> str:
    """统一 slug 格式：去掉 pa_ 前缀"""
    return slug[3:] if slug.startswith("pa_") else slug


def has_specs_changed(new_attrs: list, existing: dict, existing_values: dict | None = None) -> bool:
    """对比新旧规格（组、选项名、选项值），判断是否有变化。

    只改选项值（描述）也会判为有变化——否则网站上一直显示旧值
    （规格书修订只改数值、选项名不变时曾被跳过）。"""
    if not existing:
        return True  # 现有为空，需要更新
    existing_values = existing_values or {}

    # 构建新属性字典（统一 slug 格式）
    new_dict = {}
    new_values = {}
    for a in new_attrs:
        norm_slug = normalize_slug(a["slug"])
        if norm_slug in new_dict:
            # 重复的 slug（如 wi-fi），合并 options
            new_dict[norm_slug]["options"] = sorted(
                set(new_dict[norm_slug]["options"]) | set(a.get("options", []))
            )
        else:
            new_dict[norm_slug] = {
                "name": a.get("name", ""),
                "options": sorted(a.get("options", [])),
            }
        new_values.setdefault(norm_slug, {}).update(a.get("optionValues") or {})

    # 构建现有属性字典（统一 slug 格式；WP term 名会把 & 存成 &amp;，对比前还原）
    import html as _html

    def _unescape_opt(names):
        # WP term 名会 HTML 转义 &，且旧 term 可能与新名仅大小写不同
        # （如 Remote management vs Remote Management）——大小写不敏感比对，
        # 否则历史遗留 term 会让每次运行都误判有变化
        return sorted(_html.unescape(n).casefold() for n in names)

    existing_dict = {}
    for slug, info in existing.items():
        existing_dict[normalize_slug(slug)] = {
            "name": info.get("name", ""),
            "options": _unescape_opt(info.get("options", [])),
        }

    # 对比
    if set(new_dict.keys()) != set(existing_dict.keys()):
        log(f"属性组数量不同: 新={len(new_dict)}, 现有={len(existing_dict)}")
        return True

    for slug in new_dict:
        if _unescape_opt(new_dict[slug]["options"]) != existing_dict[slug]["options"]:
            log(f"属性组 '{slug}' 选项有变化: 新={len(new_dict[slug]['options'])}, 现有={len(existing_dict[slug]['options'])}")
            return True
        nv = new_values.get(slug, {})
        ev = {k: v for k, v in (existing_values.get(slug) or {}).items()}
        # 去掉首尾空白、还原实体、忽略大小写再比，避免 WP 端 term 名差异导致每次误判
        norm_nv = {_html.unescape(k).strip().casefold(): (v or "").strip() for k, v in nv.items()}
        norm_ev = {_html.unescape(k).strip().casefold(): (v or "").strip() for k, v in ev.items()}
        if norm_nv != norm_ev:
            diff_keys = [k for k in set(norm_nv) | set(norm_ev) if norm_nv.get(k) != norm_ev.get(k)]
            log(f"属性组 '{slug}' 选项值有变化: {diff_keys[:5]}")
            return True

    return False


def upload_specs(product_id: int, attrs: list, site: str, force: bool = False, dry_run: bool = False):
    """增量上传规格属性（对比现有规格，只在有变化时更新；含骤降 >50% 熔断保护）。
    失败重试 3 次，仍失败则抛出异常。
    """
    if not attrs:
        log("无规格属性可上传")
        return "EMPTY"

    # 获取现有规格
    state = get_existing_specs(product_id, site)
    existing = state["groups"]
    log(f"现有规格: {len(existing)} 个属性组")

    # 熔断保护：线上 >=4 个属性组且本次骤降超过 50%，拦下不覆盖
    if not force and len(existing) >= 4 and len(attrs) < len(existing) * 0.5:
        raise RuntimeError(
            f"熔断拦截：规格属性组骤降超过 50%（线上 {len(existing)} 组 → 本次 {len(attrs)} 组），确需大幅删减请加 --force"
        )

    # 对比
    if not force and not has_specs_changed(attrs, existing, state["values"]):
        log("规格无变化，跳过上传")
        return "NO_CHANGE"

    if dry_run:
        log(f"[DRY-RUN] 拟更新产品 ID={product_id}: 线上 {len(existing)} 组 → 本次 {len(attrs)} 组 | 组名={[a['name'] for a in attrs]}")
        return "DRY_RUN_UPDATE"

    log("检测到规格变化，开始上传...")
    # 保存临时 JSON（在全部重试结束后统一清理，避免第 1 次失败后删掉文件导致第 2/3 次重试报错）
    tmp_file = REPO_ROOT / f"tmp_specs_{product_id}.json"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(attrs, f, ensure_ascii=False, indent=2)

    max_retries = 3
    try:
        for attempt in range(1, max_retries + 1):
            env = os.environ.copy()
            env["WP_SITE"] = site
            env["WP_URL"] = SITES[site]["wp_url"]
            env["WP_USER"] = os.environ.get(f"WP_{site.upper()}_USER", "admin")
            env["WP_APP_PASSWORD"] = os.environ.get(f"WP_{site.upper()}_APP_PASSWORD", "")
            env["PYTHONIOENCODING"] = "utf-8"

            cmd = [sys.executable, str(SPECS_PKG / "upload_specs.py"), str(product_id), str(tmp_file)]
            result = subprocess.run(
                cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env
            )

            log(f"stdout:\n{result.stdout}")
            if result.stderr:
                log(f"stderr:\n{result.stderr}")

            if result.returncode == 0:
                log("上传成功")
                break
            else:
                log(f"upload_specs.py 失败 (attempt {attempt}/{max_retries}): exit {result.returncode}")
                if attempt < max_retries:
                    import time
                    time.sleep(5)
                else:
                    raise RuntimeError(f"upload_specs.py 重试 {max_retries} 次后仍失败")
    finally:
        if tmp_file.exists():
            tmp_file.unlink()


def main():
    parser = argparse.ArgumentParser(description="规格文档自动同步到 WordPress")
    parser.add_argument("--md-path", help="指定单个 md 文件路径（跳过 git diff）")
    parser.add_argument("--dry-run", action="store_true", help="干跑模式：只提取审查与线上对比，不写线上")
    parser.add_argument("--force", action="store_true", help="强制上传（跳过无变化检测与骤降熔断）")
    args = parser.parse_args()

    log("=== 规格文档自动同步 ===")

    if args.md_path:
        if is_special_datasheet(args.md_path):
            log(f"跳过: special 目录文件不同步官网 ({args.md_path})")
            return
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

    log(f"检测到 {len(files)} 个变更文件（dry_run={args.dry_run}, force={args.force}）:")
    for f in files:
        log(f"  - {f}")

    success = 0
    failed = 0
    skipped = 0

    for f in files:
        try:
            norm_f = f.replace("\\", "/").lstrip("./")
            if norm_f in sec_skip_set:
                log(f"跳过: 安全守门已标记跳过空壳规格书 ({f})")
                skipped += 1
                continue

            if is_special_datasheet(f):
                log(f"跳过: special 目录文件不同步官网 ({f})")
                skipped += 1
                continue

            info = parse_path(f)
            if not info:
                log(f"跳过: 无法解析路径 {f}")
                skipped += 1
                continue

            md_content = ""
            try:
                md_content = Path(f).read_text(encoding="utf-8", errors="replace")
            except Exception:
                pass
            product = find_product_by_name(
                info["product"], info["site"], md_content=md_content, subdir=info.get("subdir", ""), file_path=f
            )
            if not product:
                skipped += 1
                continue

            attrs = extract_specs(f)
            if not attrs:
                skipped += 1
                continue

            upload_specs(product["id"], attrs, info["site"], force=args.force, dry_run=args.dry_run)
            success += 1
        except Exception as e:
            log(f"错误: {f} - {e}")
            failed += 1

    log(f"\n=== 同步完成 ===")
    log(f"成功: {success}, 失败: {failed}, 跳过: {skipped}")
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
