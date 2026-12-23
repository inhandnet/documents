#!/usr/bin/env python3
"""GitHub Issues 静默自动分类与打标脚本（纯标准库，零外部依赖）。

核心原则（2026-12 改版）：
  1. 静默打标、不发 GitHub 零散邮件：
     - 默认仅更新 Labels（`series:*` + `type:补资料`/`type:修Bug` + `status:待处理`）；
     - 不自动 Assign、不 @提及、不发刷屏评论，避免 GitHub 触发非工作时间或逐条邮件轰炸，
       也无需同事修改各自的 GitHub 全局通知设置。
     - 统一由 `notify_issues_digest.py` 在工作日北京时间 10:00 按产品经理团队发 1 封 SMTP 汇总邮件。
  2. 严格白名单 + 防「连坐」：
     - 严格复用仓库已有 `series:*` 标签（绝不为陌生词自动建标签）；
     - 区分「需要实际修改其文档的主责系列」与「正文顺带举例提及的系列」，避免一单挂 8~9 个无关系列。
  3. 严格边界（宁缺毋滥）：
     - `type:补资料`：文档里本来没写/缺失的内容；
     - `type:修Bug`：现有文档里已经写了但写错/矛盾/放错目录/死链/笔误；
     - 单纯「A文档写了、B文档没写」无矛盾时不打 `type:修Bug`；要求 AI 给出具体依据自证。
     - 不再单独分派技术支持，所有工单统一按产品系列归口对应产品经理团队。

用法：
  python scripts/triage_issue.py --issue 107 [--force] [--dry-run]
  python scripts/triage_issue.py --backfill [--force] [--dry-run]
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
DEFAULT_LLM_MODEL = "deepseek-v4.1-flash"

# 跳过运维/系统告警/人工标记免分诊类标签
SKIP_LABELS = {"eol-sync", "ops-alert", "no-triage"}

# 标准管理标签（名称 -> (颜色hex无#, 描述)）
LABEL_SPECS = {
    "type:补资料": ("1d76db", "文档缺失规格参数/认证/订货信息/配件或语种版本，需补充"),
    "type:修Bug": ("d93f0b", "现有文档存在数值写错/前后矛盾/放错目录/死链/笔误等问题，需修正"),
    "status:待处理": ("fbca04", "已分类待产品经理团队跟进"),
    "status:wontfix": ("cfd3d7", "经确认无法处理或不予修改"),
    "直接修改": ("d93f0b", "错处明确，现有资料即可定对错，直接修改文档"),
    "核实参数": ("fbca04", "资料前后或中英文打架，需产品经理确认准数后修改"),
    "补充资料": ("1d76db", "产品已具备但缺参数、型号、证书或配置说明，需补充文档"),
    "回复即可": ("7057ff", "无需改规格书，在评论区回复支持/不支持/对外口径即可关单"),
    "待关闭": ("cfd3d7", "疑似重复、停产、误报、过细参数或内部敏感信息，交管理员复核关闭"),
}
ACTION_LABELS = ("直接修改", "核实参数", "补充资料", "回复即可", "待关闭")
LEGACY_TYPE_LABELS = {"type:doc-gap", "type:doc-bug"}
CAT_ORDER = {"补资料": 0, "修Bug": 1}

# 产品型号/中文别名 → 标准系列名映射提示（仅当目标系列存在于仓库白名单时放行）
EXTRA_SERIES_HINTS = [
    ("InCloud Manager", ("InCloudManager", "InCloud Manager", "小星云管家", "XINGYUN-MANAGER")),
    ("Eagle", ("Eagle", "白鹰能源管家", "Eagle Energy Management")),
    ("Device Manager", ("Device-Manager", "Device Manager", "Device Manger")),
    ("DeviceLive", ("DeviceLive",)),
    ("DeviceSupervisor", ("DeviceSupervisor", "DeviceSupervisor Agent", "DSA")),
    ("InConnect", ("InConnect", "InConnect-Service")),
    ("InFMS", ("InFMS", "InFMS Cloud", "InFMS-Cloud")),
    ("AI Vending Cloud", ("AI Vending Cloud", "智能售货机云平台")),
    ("InVision ADAS", ("InVision ADAS",)),
    ("Smart Kit", ("Smart Kit",)),
    ("xEnergy", ("xEnergy",)),
    ("InBOX", ("InBOX",)),
    ("InPAD", ("InPAD",)),
    ("InDTU", ("InDTU",)),
    ("InBOT", ("InBOT",)),
    ("InCam", ("InCam",)),
    ("InLink", ("InLink",)),
    ("LoRaWAN", ("LoRaWAN-Terminals", "LoRaWAN")),
    ("Mo", ("MO62A", "MO68A", "Mo 62A", "Mo 68A")),
    ("XCR", ("XCR",)),
    ("EAP", ("EAP",)),
    ("OAP", ("OAP",)),
    ("CPE", ("CPE",)),
    ("FWA", ("FWA",)),
    ("ODU", ("ODU",)),
    ("ISM", ("ISM",)),
    ("ISE", ("ISE",)),
    ("IWOC", ("IWOC",)),
    ("IWOM", ("IWOM",)),
    ("IWOS", ("IWOS",)),
    ("Core", ("Core",)),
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
    ("FC", ("FC",)),
    ("MG", ("MG",)),
    ("AE", ("AE",)),
    ("LT", ("LT",)),
    ("MDT", ("MDT",)),
    ("RC", ("RC",)),
    ("SGB", ("SGB",)),
    ("SG", ("SG",)),
]


# ========== GitHub REST API 工具 ==========
def gh_request(method: str, path: str, token: str, payload: dict | None = None):
    url = f"https://api.github.com{path}"
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    last_err: Exception | None = None
    for attempt in range(3):
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        req.add_header("User-Agent", "inhand-documents-triage/3.0")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        if data is not None:
            req.add_header("Content-Type", "application/json; charset=utf-8")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, (json.loads(raw) if raw.strip() else None)
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            if e.code in (429, 500, 502, 503, 504) and attempt < 2:
                time.sleep(2 * (attempt + 1))
                continue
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
    """实时拉取仓库已存在的 series:* 标签，返回去掉前缀后的白名单系列列表。"""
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
    if dry_run or name not in LABEL_SPECS:
        return
    color, desc = LABEL_SPECS[name]
    gh_request("POST", f"/repos/{repo}/labels", token, {
        "name": name,
        "color": color,
        "description": desc,
    })


# ========== 产品目录加载与系列白名单归一 ==========
def load_catalog() -> tuple[list[dict], dict[str, str]]:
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


def build_catalog_prompt_text(products: list[dict]) -> str:
    lines = []
    for p in products:
        pid = str(p.get("id", "")).strip()
        if not pid or pid in ("EOL-Products", "EOL Products"):
            continue
        aliases = [str(a).strip() for a in (p.get("aliases") or []) if a and str(a).strip() != pid]
        lines.append(f"{pid}({','.join(aliases[:3])})" if aliases else pid)
    return "; ".join(lines)


def normalize_series_name(raw: str, allowed_series: list[str]) -> str:
    """严格将系列/型号归一到仓库白名单系列；不在白名单一律返回空串，绝不乱建标签。"""
    s = raw.strip()
    if s.lower().startswith("series:"):
        s = s[7:].strip()
    if not s or not allowed_series:
        return ""

    allowed_ci = {x.lower(): x for x in allowed_series}
    allowed_compact = {re.sub(r"[\s_\-]+", "", x.lower()): x for x in allowed_series}
    if s.lower() in allowed_ci:
        return allowed_ci[s.lower()]
    sc = re.sub(r"[\s_\-]+", "", s.lower())
    if sc in allowed_compact:
        return allowed_compact[sc]

    for existing in sorted(allowed_series, key=len, reverse=True):
        ec = re.sub(r"[\s_\-]+", "", existing.lower())
        if len(ec) >= 2 and sc.startswith(ec):
            rest = sc[len(ec):]
            if not rest or rest[0].isdigit():
                return existing

    for canonical, aliases in EXTRA_SERIES_HINTS:
        target = allowed_ci.get(canonical.lower()) or allowed_compact.get(re.sub(r"[\s_\-]+", "", canonical.lower()))
        if not target:
            continue
        for a in aliases:
            ac = re.sub(r"[\s_\-]+", "", a.lower())
            if sc == ac or (len(ac) >= 2 and sc.startswith(ac) and (len(sc) == len(ac) or sc[len(ac)].isdigit())):
                return target

    return ""


def extract_products_from_text(text: str, lookup: dict[str, str]) -> list[str]:
    found: list[str] = []
    for key in sorted(lookup.keys(), key=len, reverse=True):
        if len(key) < 3:
            continue
        if re.search(rf"(?<![A-Za-z0-9]){re.escape(key)}(?![A-Za-z0-9])", text, re.IGNORECASE):
            pid = lookup[key]
            if pid not in found:
                found.append(pid)
            if len(found) >= 6:
                break
    return found


# ========== 规则兜底（仅当无 LLM Key 或 API 异常时启用） ==========
def fallback_classify(
    title: str,
    body: str,
    existing_series: list[str],
    allowed_series: list[str],
    lookup: dict[str, str],
) -> dict:
    if existing_series:
        series_found = list(existing_series)
    else:
        text = f"{title}\n{body}"
        products = extract_products_from_text(text, lookup)
        series_found = []
        for p in products:
            s = normalize_series_name(p, allowed_series)
            if s and s not in series_found:
                series_found.append(s)
        for s in allowed_series:
            if re.search(rf"(?<![A-Za-z0-9]){re.escape(s)}(?![A-Za-z0-9])", text, re.IGNORECASE):
                if s not in series_found:
                    series_found.append(s)

    title_l = title.lower()
    strict_bug_kw = ("放错", "错放", "死链", "404", "乱码", "笔误", "错别字", "写错", "矛盾", "冲突")
    is_bug = any(k in title_l for k in strict_bug_kw)
    cats = ["修Bug"] if is_bug else ["补资料"]
    action = "核实参数" if any(k in title_l for k in ("矛盾", "冲突", "不一致")) else ("直接修改" if is_bug else "补充资料")
    return {
        "series": series_found[:5],
        "categories": cats,
        "action": action,
        "pm_todo": "",
        "reason": "规则兜底（未调用 LLM）",
        "llm_ok": False,
    }


# ========== DeepSeek 严格边界分类 ==========
def llm_classify(
    title: str,
    body: str,
    existing_series: list[str],
    allowed_series: list[str],
    products_catalog: list[dict],
    lookup: dict[str, str],
) -> dict:
    api_key = (os.environ.get("DOC_LLM_API_KEY") or os.environ.get("LLM_API_KEY") or "").strip()
    api_url = (os.environ.get("DOC_LLM_API_URL") or os.environ.get("LLM_API_URL") or DEFAULT_LLM_URL).strip() or DEFAULT_LLM_URL
    model = (os.environ.get("DOC_LLM_MODEL") or os.environ.get("LLM_MODEL") or DEFAULT_LLM_MODEL).strip() or DEFAULT_LLM_MODEL

    if not api_key:
        print("[INFO] LLM API key not set; using rule fallback.")
        return fallback_classify(title, body, existing_series, allowed_series, lookup)

    series_text = ", ".join(allowed_series)
    catalog_text = build_catalog_prompt_text(products_catalog)

    system_prompt = (
        "你是映翰通（InHand Networks）产品文档仓库的 Issue 严格审校与打标助手。\n"
        "请阅读 Issue 标题与正文，严格遵守以下两条原则，只输出 JSON：\n\n"
        "【一、主责产品系列 primary_series（防连坐 + 严格白名单）】\n"
        "1. 只列出**需要实际修改其文档（规格书/手册/认证等）的主责系列**，优先参考正文「## 源文件」列表。\n"
        "2. 严禁把正文里只是举例子/背景顺带提及的系列塞进 primary_series（例如《小星云管家未列接入设备清单》里顺带举例 ER/ES/CR/FWA，只需改 InCloud Manager，不要连坐硬件系列）。\n"
        "3. 必须严格从给定【允许的白名单系列】中精确选取（保持原大小写与空格），严禁编造白名单外的新系列名；"
        "若无具体产品归属（如测试单/通用问题），返回空数组 []。\n\n"
        "【二、问题归类 categories（宁缺毋滥，严格划清边界）】\n"
        "取值只能是 \"补资料\"、\"修Bug\" 或两者皆有（也可为 \"跳过\" 用于明显测试单）：\n"
        "1. \"补资料\"：仅当文档里**本来没写/缺少**内容时才打（缺参数值、缺认证/检测报告、缺订货号/配件、缺某语言版本、未说明是否支持某功能）。须填 gap_evidence。\n"
        "2. \"修Bug\"：仅当现有文档里**已经写了但写错/自相矛盾/放错目录/死链/笔误**时才打（同一参数数值冲突、两处已有说法直接矛盾、文件放错型号目录、死链 404/图裂、明显笔误或错误步骤）。须填 bug_evidence。\n"
        "3. **严禁误打**：\n"
        "   - 单纯「A文档写了、B文档没写」或中英文区域型号详略不同，如果没有互相冲突的数值/结论，只打 \"补资料\"，**不打** \"修Bug\"！\n"
        "   - 绝大多数工单只打 1 个标签；只有同一条 Issue 明确包含两件独立事项（既有缺失内容要补，又有已有内容写错/矛盾/放错要修）时，才允许同时打两个标签。\n\n"
        "【三、处理动作 action（5 选 1，按产品经理要做的事分流）】\n"
        "必须从以下 5 个中文值中精确选 1 个：\n"
        "- \"直接修改\"：错处明确，现有资料就能定对错（如放错文件/目录、明显笔误、死链、官网对比表漏抄错写），照改即可。\n"
        "- \"核实参数\"：资料前后或中英文说法打架，需要产品经理确认一个准数后再改。\n"
        "- \"补充资料\"：产品确定具备该能力/型号/认证，但缺常规参数、型号表、证书或配置说明，需补充文档。\n"
        "- \"回复即可\"：资料从没提过的冷门功能/认证/定制问法，无需改规格书，产品经理在评论区回复“支持/不支持/不公开”或一句对外口径即可关单。\n"
        "- \"待关闭\"：明显重复、已停产型号、纯误报、单客标书过度微观的底层参数（5G 波形/SRS、标准频段拆频率、CPU 核数、铝合金牌号、满载细分功耗），或要求公开内部/供应链敏感信息（SoC 芯片型号、蜂窝模组厂商/型号、内部物料号、完整原始检测报告）。注意：若同一条里既混了挑刺、又确实包含明确的参数矛盾或放错文件，选 \"核实参数\" 或 \"直接修改\"，不要误判为 \"待关闭\"。\n\n"
        "同时输出 pm_todo（不超过 32 字的一句话行动指引，直奔主题告诉 PM 要改什么或回什么）。\n\n"
        "严格只输出一个 JSON 对象（不要 markdown 代码块）：\n"
        "{\"primary_series\": [\"ER\"], \"categories\": [\"补资料\"], \"action\": \"补充资料\", \"pm_todo\": \"核实并补充ER815最大VPN隧道数\", \"gap_evidence\": \"缺VPN隧道数说明\", \"bug_evidence\": \"\", \"reason\": \"一句话依据（35字以内）\"}"
    )

    user_prompt = (
        f"【允许的白名单系列（必须精确选用）】\n{series_text}\n\n"
        f"【标准产品目录参考】\n{catalog_text}\n\n"
        f"【Issue 标题】\n{title}\n"
        f"【当前已有 series 标签（仅供参考，可能漏标或连坐过多）】\n{existing_series}\n\n"
        f"【Issue 正文（前 3200 字）】\n{(body or '')[:3200]}"
    )

    payload = {
        "model": model,
        "temperature": 0.05,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    req_data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    parsed = None
    last_exc: Exception | None = None
    for attempt in range(3):
        req = urllib.request.Request(api_url, data=req_data, method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Authorization", f"Bearer {api_key}")
        try:
            with urllib.request.urlopen(req, timeout=50) as resp:
                resp_data = json.load(resp)
            content = resp_data["choices"][0]["message"]["content"].strip()
            content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content, flags=re.IGNORECASE).strip()
            m = re.search(r"\{.*\}", content, re.DOTALL)
            parsed = json.loads(m.group(0) if m else content)
            break
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt < 2:
                time.sleep(2 * (attempt + 1))

    if parsed is None:
        print(f"[WARN] LLM classify failed ({last_exc}); falling back to rules.")
        return fallback_classify(title, body, existing_series, allowed_series, lookup)

    raw_series = parsed.get("primary_series") or parsed.get("series") or []
    if isinstance(raw_series, str):
        raw_series = [raw_series]
    norm_series: list[str] = []
    for s in raw_series:
        ns = normalize_series_name(str(s), allowed_series)
        if ns and ns not in norm_series:
            norm_series.append(ns)

    raw_cats = parsed.get("categories") or []
    if isinstance(raw_cats, str):
        raw_cats = [raw_cats]
    gap_ev = str(parsed.get("gap_evidence") or "").strip()
    bug_ev = str(parsed.get("bug_evidence") or "").strip()

    if "跳过" in raw_cats or "测试/非正式" in raw_cats:
        return {
            "series": [],
            "categories": ["跳过"],
            "action": "待关闭",
            "pm_todo": "测试/非正式工单，建议直接关闭",
            "reason": str(parsed.get("reason") or "测试/非正式工单").strip()[:80],
            "llm_ok": True,
        }

    cats: list[str] = []
    for c in raw_cats:
        cs = str(c).strip()
        if cs in ("补资料", "修Bug") and cs not in cats:
            cats.append(cs)

    # 证据自检：无有效证据时剔除对应标签，严防顺手乱打
    if "修Bug" in cats and bug_ev in ("", "无", "无Bug", "无明显Bug", "暂无"):
        cats = [c for c in cats if c != "修Bug"]
    if "补资料" in cats and gap_ev in ("", "无", "无缺资料", "暂无"):
        cats = [c for c in cats if c != "补资料"]
    if not cats:
        cats = ["补资料"]
    cats.sort(key=lambda x: CAT_ORDER[x])

    raw_action = str(parsed.get("action") or "").strip()
    if raw_action not in ACTION_LABELS:
        raw_action = "核实参数" if "修Bug" in cats else "补充资料"
    pm_todo = str(parsed.get("pm_todo") or "").strip().replace("\n", " ")[:60]

    return {
        "series": norm_series[:5],
        "categories": cats,
        "action": raw_action,
        "pm_todo": pm_todo,
        "reason": str(parsed.get("reason") or "").strip()[:80],
        "llm_ok": True,
    }


# ========== 单条 Issue 静默打标 ==========
def triage_one(
    repo: str,
    token: str,
    issue: dict,
    allowed_series: list[str],
    products_catalog: list[dict],
    lookup: dict[str, str],
    dry_run: bool,
    force: bool = False,
    meta_map: dict | None = None,
) -> bool:
    if "pull_request" in issue:
        return False
    num = int(issue["number"])
    title = str(issue.get("title") or "")
    body = str(issue.get("body") or "")
    existing_labels = [str(lb["name"]) for lb in (issue.get("labels") or [])]
    existing_set = set(existing_labels)

    if existing_set & SKIP_LABELS:
        print(f"[SKIP] #{num}: skip label ({existing_set & SKIP_LABELS})")
        return False

    has_type = ("type:补资料" in existing_set or "type:修Bug" in existing_set)
    has_action = bool(existing_set & set(ACTION_LABELS))
    already_triaged = (has_type and has_action)
    if already_triaged and not force:
        return False

    existing_series = [
        normalize_series_name(lb[7:], allowed_series)
        for lb in existing_labels
        if lb.startswith("series:") and len(lb) > 7
    ]
    existing_series = [s for s in dict.fromkeys(existing_series) if s]

    ai_res = llm_classify(title, body, existing_series, allowed_series, products_catalog, lookup)
    if ai_res["categories"] == ["跳过"]:
        print(f"[SKIP] #{num}: non-doc/test issue ({ai_res['reason']})")
        return False

    # LLM 成功时采用 AI 审定主责系列（防连坐）；若 LLM 失败回退则保留原有效 series
    series_list = ai_res["series"] if ai_res.get("llm_ok") else (existing_series or ai_res["series"])
    categories = ai_res["categories"]
    action = ai_res.get("action") or ("核实参数" if "修Bug" in categories else "补充资料")

    if meta_map is not None:
        meta_map[str(num)] = {
            "action": action,
            "todo": ai_res.get("pm_todo") or "",
            "reason": ai_res.get("reason") or "",
        }

    # 仅保留非托管标签，用审定后的 series:* + type:* + 动作标签 + status:待处理 替换
    new_labels = [
        lb for lb in existing_labels
        if not lb.startswith("series:")
        and not lb.startswith("product:")
        and lb not in LEGACY_TYPE_LABELS
        and lb not in ("type:补资料", "type:修Bug")
        and lb not in ACTION_LABELS
    ]
    for s in series_list:
        lb = f"series:{s}"
        if lb not in new_labels:
            new_labels.append(lb)
    for c in categories:
        lb = f"type:{c}"
        if lb not in new_labels:
            new_labels.append(lb)
    if action in ACTION_LABELS and action not in new_labels:
        new_labels.append(action)
    if "status:wontfix" not in existing_set and "wontfix" not in existing_set and "status:待处理" not in new_labels:
        new_labels.append("status:待处理")

    print(
        f"[LABEL] #{num} | series={series_list} | cats={categories} | action={action} | "
        f"changed={set(new_labels) != existing_set} | todo={ai_res.get('pm_todo') or '-'}"
    )

    if dry_run or set(new_labels) == existing_set:
        return True

    for lb in new_labels:
        if lb in LABEL_SPECS and lb not in existing_set:
            ensure_label(repo, token, lb, dry_run=False)

    # 静默仅 PATCH labels：不 Assign、不评论，GitHub 零邮件打扰
    code, resp = gh_request("PATCH", f"/repos/{repo}/issues/{num}", token, {"labels": new_labels})
    if code >= 300:
        print(f"[ERROR] #{num}: failed to set labels (HTTP {code}): {resp}")
        return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="Silent AI auto-labeler for GitHub Issues.")
    ap.add_argument("--issue", type=int, help="单条 Issue 编号")
    ap.add_argument("--backfill", action="store_true", help="批量静默补标所有未分类的 open issues")
    ap.add_argument("--force", action="store_true", help="强制重跑已分类过的 Issue")
    ap.add_argument("--dry-run", action="store_true", help="仅打印计划，不修改 GitHub")
    ap.add_argument("--meta-out", default="", help="可选：将本次 AI 提炼的动作与一句话指引写入 JSON 供邮件脚本读取")
    args = ap.parse_args()

    repo = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO).strip() or DEFAULT_REPO
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token and not args.dry_run:
        print("[ERROR] GITHUB_TOKEN is required.", file=sys.stderr)
        return 1

    allowed_series = fetch_repo_series(repo, token)
    products_catalog, lookup = load_catalog()
    print(f"[INFO] Loaded {len(allowed_series)} whitelisted series, {len(products_catalog)} catalog products.")

    meta_map: dict[str, dict] = {}
    if args.meta_out and os.path.isfile(args.meta_out):
        try:
            with open(args.meta_out, "r", encoding="utf-8") as mf:
                loaded_m = json.load(mf)
                if isinstance(loaded_m, dict):
                    meta_map.update(loaded_m)
        except Exception:
            pass

    def _save_meta() -> None:
        if args.meta_out:
            try:
                Path(args.meta_out).parent.mkdir(parents=True, exist_ok=True)
                with open(args.meta_out, "w", encoding="utf-8") as mf:
                    json.dump(meta_map, mf, ensure_ascii=False, indent=2)
            except Exception as exc:
                print(f"[WARN] Failed to write meta-out {args.meta_out}: {exc}")

    if args.issue:
        code, issue = gh_request("GET", f"/repos/{repo}/issues/{args.issue}", token)
        if code != 200 or not isinstance(issue, dict):
            print(f"[ERROR] Failed to fetch issue #{args.issue}: HTTP {code}", file=sys.stderr)
            return 1
        triage_one(repo, token, issue, allowed_series, products_catalog, lookup, dry_run=args.dry_run, force=args.force, meta_map=meta_map)
        _save_meta()
        return 0

    if args.backfill:
        page = 1
        scanned = 0
        triaged = 0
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
                scanned += 1
                if triage_one(repo, token, it, allowed_series, products_catalog, lookup, dry_run=args.dry_run, force=args.force, meta_map=meta_map):
                    triaged += 1
            if len(items) < 100:
                break
            page += 1
        _save_meta()
        print(f"[DONE] Scanned {scanned} open issue(s), processed {triaged}.")
        return 0

    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
