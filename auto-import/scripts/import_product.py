#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新产品自动导入：从 GitHub 仓库的规格书 md 一键生成 WordPress 产品页草稿。

流程：
  1. 从 GitHub 拉取 md 内容
  2. 调 Claude API 提取闪光点（含选图标）
  3. 生成 products_{lang}/{model}.json
  4. 调用 node clone_highlights.js 克隆产品，得到新 ID
  5. 从 md 提取规格属性
  6. 调用 upload_specs.py 上传规格

用法：
  python import_product.py --md-path docs/zh/IG532/Datasheets/通用/IG532规格书_V1.0.md \
                           --site zh \
                           --product IG532
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# 依赖
import requests

# LLM 配置（OpenAI 兼容格式，支持阿里云 DeepSeek 等；兼容 DOC_LLM_* 与 LLM_*）
LLM_API_URL = os.environ.get("DOC_LLM_API_URL") or os.environ.get("LLM_API_URL") or "https://llm-tg3jkhnwwk1q7xif.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/chat/completions"
LLM_API_KEY = os.environ.get("DOC_LLM_API_KEY") or os.environ.get("LLM_API_KEY") or ""
LLM_MODEL = os.environ.get("DOC_LLM_MODEL") or os.environ.get("LLM_MODEL") or "deepseek-v4.1-flash"

# 项目根目录（自动导入产品/）
REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
ONBOARDING_DIR = REPO_ROOT / "onboarding"
HIGHLIGHTS_PKG = ONBOARDING_DIR / "highlights-import"
SPECS_PKG = ONBOARDING_DIR / "specs-import"

# GitHub 配置
GITHUB_RAW_BASE = os.environ.get("GITHUB_RAW_BASE", "https://raw.githubusercontent.com/inhandnet/documents/master/")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

# 站点配置（全部从环境变量读取，不硬编码域名）
SITES = {
    "zh": {
        "wp_url": os.environ.get("WP_ZH_URL", ""),
        "icon_url": os.environ.get("WP_ZH_ICON_URL", ""),
        "template_id": int((os.environ.get("WP_ZH_TEMPLATE_ID") or "0").strip() or "0"),
    },
    "en": {
        "wp_url": os.environ.get("WP_EN_URL", ""),
        "icon_url": os.environ.get("WP_EN_ICON_URL", ""),
        "template_id": int((os.environ.get("WP_EN_TEMPLATE_ID") or "0").strip() or "0"),
    },
}

DATASHEET_DIRS = {"datasheets", "specifications", "specs", "规格书"}


def is_special_datasheet(file_path: str) -> bool:
    """判断路径是否位于 Datasheets/special/（含嵌套子目录）下。"""
    lower_parts = [seg.lower() for seg in str(file_path or "").replace("\\", "/").split("/") if seg]
    has_datasheet = any(seg in DATASHEET_DIRS or "datasheet" in seg for seg in lower_parts)
    return has_datasheet and ("special" in lower_parts)


def log(msg):
    print(f"\n[IMPORT] {msg}", flush=True)


def fetch_md_from_github(md_path: str) -> str:
    """读取 md 内容（优先本地路径，否则从 GitHub raw 拉取）"""
    local_path = Path(md_path)
    if local_path.exists():
        log(f"读取本地 md: {local_path}")
        content = local_path.read_text(encoding="utf-8")
        log(f"读取成功，长度 {len(content)} 字符")
        return content

    # 本地没有则从 GitHub raw 拉（兼容非 checkout 场景）
    url = GITHUB_RAW_BASE + md_path
    headers = {}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    log(f"从 GitHub 拉取 md: {url}")
    r = requests.get(url, headers=headers, timeout=60)
    if r.status_code != 200:
        raise RuntimeError(f"拉取 md 失败: HTTP {r.status_code}\n{r.text}")

    content = r.text
    log(f"拉取成功，长度 {len(content)} 字符")
    return content


def extract_highlights_with_claude(md_content: str, product: str, site: str) -> dict:
    """调 LLM（OpenAI 兼容 API）从 md 提取闪光点 + 选图标"""
    llm_key = LLM_API_KEY
    if not llm_key:
        raise RuntimeError("LLM_API_KEY 环境变量未设置")

    # 读取可用图标列表
    icons_file = SCRIPTS_DIR / "core-product-icons.json"
    with open(icons_file, "r", encoding="utf-8") as f:
        icon_list = json.load(f)
    icon_names = [i["name"] for i in icon_list]

    if site == "zh":
        prompt = f"""你是一位专业的工业物联网产品文案专家。请从下面的规格书 markdown 中提取以下信息，用于生成 WordPress 产品落地页。

产品型号：{product}
目标语言：中文（所有文案必须使用中文输出，专业术语与型号保留英文）

严格长度与风格要求（对齐官网现有产品页视觉排版，务必遵守）：
1. productName：产品型号（如 "{product}"）
2. title：产品主标题（如 "{product} 工业级蜂窝路由器" 或 "{product} 多串口边缘网关"，8-18 字）
3. sectionTitle：特性区副标题（产品定位/核心场景，14-24 字，如 "面向高带宽工业联网的云管理型 5G 工业路由器"）
4. oneLiner：首屏 Banner 简介（70-100 字，1-2 句完整介绍：交代目标场景 + 核心硬件/网络能力 + 带来的价值，不要只写一句短口号，也严禁超过 105 字）
5. cards：5 张特性卡片，每张包含：
   - title：特性标题（4-10 字，精炼有力）
   - desc：卡片描述（35-60 字，1-2 句话，紧凑展示关键参数与核心收益，严禁超过 65 字）
   - icon：从下方"可用图标"中选择一个最匹配的 SVG 文件名
   - 5 张卡片的 icon 必须互不相同

可用图标（必须严格从下列文件名中选择）：
{json.dumps(icon_names, ensure_ascii=False)}

选择图标原则：
- 优先匹配标题或描述的关键词（如"多串口"→MultiDevice.svg，"协议"→Protocol.svg）
- 5 张卡片覆盖不同维度（网络接入、可靠性/冗余、接口/协议、安全、云管理/工业防护等）

只输出严格的 JSON，不要包含任何 markdown 代码块标记或多余说明：
{{"productName": "...", "title": "...", "sectionTitle": "...", "oneLiner": "...", "cards": [{{"icon": "...svg", "title": "...", "desc": "..."}}]}}

规格书内容：
---
{md_content}
---
"""
    else:
        prompt = f"""You are a senior industrial IoT product copywriter. Extract structured landing-page copy from the datasheet markdown below for WordPress.

Product Model: {product}
Target Language: English (all copy must be in natural, concise B2B English)

Strict length & style guidelines (matched to live InHand product pages — follow closely):
1. productName: Exact product model (e.g., "{product}")
2. title: Hero product title (e.g., "{product} Industrial Cellular Router", 3-7 words)
3. sectionTitle: Highlights section heading (5-9 words / 35-60 chars, e.g., "Secure, Resilient Connectivity for Critical Infrastructure")
4. oneLiner: Hero banner summary (20-32 words / 150-220 chars, 1-2 complete sentences covering target scenarios, key capabilities, and management/reliability value — NOT a short 4-word tagline)
5. cards: Exactly 5 feature cards, each with:
   - title: Concise card heading (2-5 words, ≤35 chars)
   - desc: Crisp card description (15-24 words / 105-160 chars, 1-2 short sentences highlighting concrete specs & benefits — NEVER exceed 26 words)
   - icon: Best-matching SVG filename from the Available Icons list below
   - All 5 icons must be unique

Available Icons (choose exact filenames only):
{json.dumps(icon_names, ensure_ascii=False)}

Icon selection rules:
- Match keywords in each card's title/description (e.g., serial/multi-port -> MultiDevice.svg, protocol -> Protocol.svg)
- Cover 5 distinct dimensions (connectivity, redundancy/failover, interfaces/protocols, security, cloud management/industrial design)

Output strict JSON only, with no markdown code fences or extra text:
{{"productName": "...", "title": "...", "sectionTitle": "...", "oneLiner": "...", "cards": [{{"icon": "...svg", "title": "...", "desc": "..."}}]}}

Datasheet content:
---
{md_content}
---
"""

    log("调 LLM API 提取闪光点 + 选图标...")
    payload = {
        "model": LLM_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 4096,
        "temperature": 0.2,
        "enable_thinking": False,
    }
    headers = {
        "Authorization": f"Bearer {llm_key}",
        "Content-Type": "application/json",
    }
    r = requests.post(LLM_API_URL, json=payload, headers=headers, timeout=300)
    if r.status_code != 200:
        raise RuntimeError(f"LLM API 失败: HTTP {r.status_code}\n{r.text[:500]}")
    result = r.json()

    # 解析响应（OpenAI 兼容格式：choices[0].message.content）
    raw = result.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
    # 去掉可能的 markdown 代码块标记
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    try:
        result = json.loads(raw)
    except json.JSONDecodeError as e:
        # 容错：截断的 JSON 通常在最后一个完整 } 处断开，尝试修复
        last_brace = raw.rfind('}')
        if last_brace > 0:
            trimmed = raw[:last_brace + 1]
            log(f"JSON 截断，尝试从 {last_brace} 位置截断修复...")
            try:
                result = json.loads(trimmed)
                log("JSON 截断修复成功")
            except json.JSONDecodeError:
                log(f"JSON 修复失败，原始输出：\n{raw[:500]}")
                raise
        else:
            log(f"JSON 解析失败: {e}")
            log(f"原始输出：\n{raw[:500]}")
            raise

    # 校验
    required = ["productName", "title", "sectionTitle", "oneLiner", "cards"]
    for k in required:
        if k not in result:
            raise RuntimeError(f"Claude 输出缺少字段: {k}")
    if len(result["cards"]) != 5:
        log(f"警告：卡片数 {len(result['cards'])} != 5，可能需要调整 prompt")

    # 校验图标互不相同
    icons_used = [c.get("icon") for c in result["cards"]]
    if len(set(icons_used)) != len(icons_used):
        raise RuntimeError(f"图标重复: {icons_used}")

    # 校验图标在可用列表里
    for icon in icons_used:
        if icon not in icon_names:
            raise RuntimeError(f"图标不在可用列表: {icon}")

    log("Claude 提取成功")
    log(f"  产品: {result['productName']}")
    log(f"  标题: {result['title']}")
    log(f"  一句话: {result['oneLiner']}")
    log(f"  卡片: {[c['title'] for c in result['cards']]}")
    log(f"  图标: {icons_used}")

    return result


def ensure_clone_config(site: str):
    """从环境变量动态生成 clone_highlights.js 需要的 config.json（避免明文密码提交到 git）"""
    cfg_file = HIGHLIGHTS_PKG / "config.json"
    env_map = {"zh": "WP_ZH_APP_PASSWORD", "en": "WP_EN_APP_PASSWORD"}
    user_map = {"zh": "WP_ZH_USER", "en": "WP_EN_USER"}

    pw = os.environ.get(env_map.get(site, ""))
    if not pw:
        log(f"警告：环境变量 {env_map[site]} 未设置，跳过 config.json 重写（使用现有文件）")
        return

    cfg = {
        "zh": {
            "wpUrl": SITES["zh"]["wp_url"],
            "username": os.environ.get(user_map["zh"], "admin"),
            "appPassword": os.environ.get("WP_ZH_APP_PASSWORD", ""),
            "iconUrl": SITES["zh"]["icon_url"],
            "templateProductId": SITES["zh"]["template_id"],
        },
        "en": {
            "wpUrl": SITES["en"]["wp_url"],
            "username": os.environ.get(user_map["en"], "admin"),
            "appPassword": os.environ.get("WP_EN_APP_PASSWORD", ""),
            "iconUrl": SITES["en"]["icon_url"],
            "templateProductId": SITES["en"]["template_id"],
        },
    }
    with open(cfg_file, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    log(f"已动态生成 config.json:")
    log(f"  zh wpUrl={cfg['zh']['wpUrl']!r}")
    log(f"  zh templateProductId={cfg['zh']['templateProductId']!r}")
    log(f"  en wpUrl={cfg['en']['wpUrl']!r}")


def save_product_config(highlights: dict, site: str, product: str) -> Path:
    """保存产品配置 JSON 到闪光点导入技能包/products_{site}/"""
    out_dir = HIGHLIGHTS_PKG / f"products_{site}"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{product}.json"

    # clone_highlights.js 需要的字段
    config = {
        "name": product,
        "title": highlights["title"],
        "sectionTitle": highlights["sectionTitle"],
        "oneLiner": highlights["oneLiner"],
        "cards": highlights["cards"],
    }

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

    log(f"产品配置已保存: {out_file}")
    return out_file


def run_clone_highlights(config_file: Path, site: str) -> int:
    """调用 clone_highlights.js 克隆产品，返回新产品 ID"""
    log(f"调用 clone_highlights.js (site={site})")

    # 先从环境变量生成 config.json（避免明文密码）
    ensure_clone_config(site)

    cmd = [
        "node",
        str(HIGHLIGHTS_PKG / "clone_highlights.js"),
        f"--site={site}",
        f"--config={config_file}",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")

    log(f"stdout:\n{result.stdout}")
    if result.stderr:
        log(f"stderr:\n{result.stderr}")

    if result.returncode != 0:
        raise RuntimeError(f"clone_highlights.js 失败: exit {result.returncode}")

    # 从输出中解析新 ID（格式："新ID: 1215466 (草稿)"）
    match = re.search(r"新ID:\s*(\d+)", result.stdout)
    if not match:
        log("警告：未找到新 ID，请检查输出")
        raise RuntimeError("未从 clone_highlights.js 输出中解析到新 ID")

    new_id = int(match.group(1))
    log(f"克隆成功，新 ID: {new_id}")
    return new_id


def extract_specs_from_md(md_content: str) -> list:
    """从 md 提取规格属性（复用 batch_extract.py）"""
    log("提取规格属性...")

    # 导入规格提取模块
    sys.path.insert(0, str(SPECS_PKG))
    from batch_extract import parse_tables

    attrs = parse_tables(md_content)
    log(f"提取到 {len(attrs)} 个规格属性组")
    return attrs


def upload_specs(product_id: int, attrs: list, site: str):
    """调用 upload_specs.py 上传规格"""
    log(f"上传规格到产品 {product_id} (site={site})")

    # 先保存为临时 JSON
    tmp_file = REPO_ROOT / f"tmp_specs_{product_id}.json"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(attrs, f, ensure_ascii=False, indent=2)

    try:
        # 调用 upload_specs.py
        cmd = [
            sys.executable,
            str(SPECS_PKG / "upload_specs.py"),
            str(product_id),
            str(tmp_file),
        ]
        env = os.environ.copy()
        env["WP_SITE"] = site
        env["WP_URL"] = SITES[site]["wp_url"]
        env["WP_USER"] = os.environ.get(f"WP_{site.upper()}_USER", "admin")
        env["WP_APP_PASSWORD"] = os.environ.get(f"WP_{site.upper()}_APP_PASSWORD", "")
        env["PYTHONIOENCODING"] = "utf-8"  # 强制 Python 子进程用 UTF-8
        result = subprocess.run(
            cmd, capture_output=True,
            text=True, encoding="utf-8", errors="replace",
            env=env,
        )

        log(f"stdout:\n{result.stdout}")
        if result.stderr:
            log(f"stderr:\n{result.stderr}")

        if result.returncode != 0:
            raise RuntimeError(f"upload_specs.py 失败: exit {result.returncode}")

        log("规格上传成功")
    finally:
        if tmp_file.exists():
            tmp_file.unlink()


def main():
    parser = argparse.ArgumentParser(description="新产品自动导入")
    parser.add_argument("--md-path", required=True, help="规格书 md 路径（相对仓库根）")
    parser.add_argument("--site", required=True, choices=["zh", "en"], help="站点")
    parser.add_argument("--product", required=True, help="产品型号")
    args = parser.parse_args()

    log(f"=== 开始导入产品 {args.product} 到 {args.site} 站 ===")
    log(f"规格书路径: {args.md_path}")

    if is_special_datasheet(args.md_path):
        raise RuntimeError(f"拒绝导入 special 目录规格书（仅用于文档检索，不上官网）: {args.md_path}")

    # 1. 拉 md
    md_content = fetch_md_from_github(args.md_path)

    # 2. Claude 提取闪光点 + 选图标
    highlights = extract_highlights_with_claude(md_content, args.product, args.site)

    # 3. 保存产品配置
    config_file = save_product_config(highlights, args.site, args.product)

    # 4. 克隆产品，得到新 ID
    new_id = run_clone_highlights(config_file, args.site)

    # 5. 提取规格
    attrs = extract_specs_from_md(md_content)

    # 6. 上传规格
    if attrs:
        upload_specs(new_id, attrs, args.site)
    else:
        log("无规格属性可上传")

    log(f"\n=== 导入完成 ===")
    log(f"新产品 ID: {new_id}")
    log(f"状态: 草稿 (draft)")
    log(f"请人工审核：{SITES[args.site]['wp_url']}/wp-admin/post.php?post={new_id}&action=edit")

    # 输出结果 JSON（便于 GitHub Actions 使用）
    result = {
        "success": True,
        "product": args.product,
        "site": args.site,
        "new_id": new_id,
        "edit_url": f"{SITES[args.site]['wp_url']}/wp-admin/post.php?post={new_id}&action=edit",
        "highlights": highlights,
    }
    result_file = REPO_ROOT / f"import_result_{args.product}.json"
    with open(result_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    log(f"结果已保存: {result_file}")

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        log(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
