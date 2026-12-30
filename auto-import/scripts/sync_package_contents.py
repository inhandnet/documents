#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
标准包装与可选配件（Package Contents / Packing List）自动同步脚本（CI 完整版）。

复用 sync_standard_models.py 的最新线上能力：
  - git diff 变更检测（GITHUB_EVENT_BEFORE..GITHUB_SHA）
  - SEC_GATE_SKIP_FILE 内容安全守门跳过名单适配
  - 精确产品定位（显式子型号映射如 VG710/VG710-H/VG710-M → PowerIS ext-mapping → WP 精确匹配）
  - 推送至 POST /wp-json/inhand-models/v1/sync-package 写入 _inhand_package_contents_json（零改 Elementor）

支持两种标准格式：
  - 模板 A（通用列表型）：### 包装清单 / ### Package Contents（含 标准包装 + 可选配件 列表）
  - 模板 B（按 SKU 表格型）：### SKU 型号与包装清单 / ### SKU Models and Packing List（Markdown 表格）

用法：
  python sync_package_contents.py                                              # CI git diff 自动同步
  python sync_package_contents.py --dry-run                                    # 仅解析与定位，不写入线上
  python sync_package_contents.py --md-path docs/en/IR624/Datasheets/General/IR624_Datasheet_V1.1.md --dry-run
  python sync_package_contents.py --md-path docs/en/IR624/Datasheets/General/IR624_Datasheet_V1.1.md
"""

import argparse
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

PKG_HEADING_RE = re.compile(
    r'^(#{1,6})\s*(?:<span[^>]*>)?\s*([^<\n]*?'
    r'(?:SKU\s*型号与包装清单|SKU\s*Models\s*and\s*Packing\s*List|'
    r'包装清单|包装内容|包装组件|装箱清单|标准包装|'
    r'Package\s*Contents|Packing\s*List|Standard\s*Package|'
    r'Accessories\s*List\s*\([^)]*Standard[^)]*\))'
    r'[^<\n]*?)(?:</span>)?\s*$',
    re.I,
)

OPT_HEADING_RE = re.compile(
    r'^(?:#{1,6}\s*(?:<span[^>]*>)?|\*\*)\s*'
    r'(?:[\d.]+\s*)?'
    r'(可选配件|选配配件|可选附件|Optional\s+Accessories|Optional\s+Parts)'
    r'\s*\*?[:：]?\s*(?:</span>|\*\*)?\s*$',
    re.I,
)

STD_SUB_RE = re.compile(
    r'^(?:#{1,6}\s*(?:<span[^>]*>)?|\*\*)\s*'
    r'(标准包装|Standard\s+Package)'
    r'\s*\*?[:：]?\s*(?:</span>|\*\*)?\s*$',
    re.I,
)

EMPTY_VALS = {"", "-", "—", "none", "n/a", "无", "暂无"}


def log(msg: str):
    print(f"[sync-package] {msg}", flush=True)


def clean_inline(text: str) -> str:
    s = html_lib.unescape(str(text))
    s = re.sub(r'<br\s*/?>', '<br>', s, flags=re.I)
    s = re.sub(r'</?(?:strong|b|em|i|span)[^>]*>', '', s, flags=re.I)
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def parse_md_table(lines):
    tbl = [ln.strip() for ln in lines if ln.strip() and "|" in ln]
    if len(tbl) < 2:
        return None

    def split_row(line):
        line = line.strip()
        if line.startswith("|"):
            line = line[1:]
        if line.endswith("|"):
            line = line[:-1]
        return [clean_inline(c) for c in line.split("|")]

    headers = split_row(tbl[0])
    start = 1
    if len(tbl) > 1 and re.match(r'^\|?[\s:\-\|]+\|?$', tbl[1]) and "-" in tbl[1]:
        start = 2
    ncols = len(headers)
    rows = []
    for ln in tbl[start:]:
        cells = split_row(ln)
        while len(cells) < ncols:
            cells.append("")
        cells = cells[:ncols]
        if any(c for c in cells):
            rows.append(cells)
    if not headers or not rows:
        return None
    return headers, rows


def parse_package_from_markdown(md_text: str):
    """Parse Standard Package & Optional Accessories from datasheet markdown."""
    lines = md_text.splitlines()
    start_idx = -1
    start_level = 6
    heading_text = ""

    for i, ln in enumerate(lines):
        m = PKG_HEADING_RE.match(ln.strip())
        if m:
            start_idx = i
            start_level = len(m.group(1))
            heading_text = clean_inline(m.group(2))
            break

    if start_idx < 0:
        return None

    section_lines = []
    for j in range(start_idx + 1, len(lines)):
        s = lines[j].strip()
        hm = re.match(r'^(#{1,6})\s+', s)
        if hm and len(hm.group(1)) <= start_level:
            if not OPT_HEADING_RE.match(s):
                break
        section_lines.append(lines[j])

    # 1. Check if this is a SKU table (Template B)
    tbl = parse_md_table(section_lines)
    if tbl:
        headers, rows = tbl
        hdr_joined = " ".join(headers).lower()
        if any(k in hdr_joined for k in ("标准包装", "标配", "standard package", "standard")):
            return {
                "mode": "sku_table",
                "headers": headers,
                "rows": rows,
                "source_heading": heading_text,
            }
        if any(k in hdr_joined for k in ("accessory", "item", "名称", "物品")) and any(
            k in hdr_joined for k in ("quantity", "qty", "数量")
        ):
            std_items = []
            for r in rows:
                name = r[0].strip()
                qty = r[1].strip() if len(r) > 1 else ""
                remark = r[2].strip() if len(r) > 2 else ""
                if not name:
                    continue
                item = f"{name} × {qty}" if qty and qty.isdigit() else (f"{name} ({qty})" if qty else name)
                if remark and remark not in ("-", "—"):
                    item += f" ({remark})"
                std_items.append(item)
            if std_items:
                opt_items = []
                in_opt = False
                for ln in section_lines:
                    st = ln.strip()
                    if OPT_HEADING_RE.match(st):
                        in_opt = True
                        continue
                    if in_opt and re.match(r'^[-*•]\s+', st):
                        val = clean_inline(re.sub(r'^[-*•]\s+', '', st))
                        if val.lower() not in EMPTY_VALS:
                            opt_items.append(val)
                return {
                    "mode": "list",
                    "standard_package": std_items,
                    "optional_accessories": opt_items,
                    "source_heading": heading_text,
                }

    # 2. Otherwise parse Template A (bullet list)
    std_items = []
    opt_items = []
    cur = "std"
    for ln in section_lines:
        st = ln.strip()
        if not st:
            continue
        if STD_SUB_RE.match(st):
            cur = "std"
            continue
        if OPT_HEADING_RE.match(st):
            cur = "opt"
            continue
        m_inline_opt = re.match(r'^\*{0,2}(?:可选配件|Optional\s+Accessories)\*{0,2}[:：]\s*(.+)$', st, re.I)
        if m_inline_opt:
            cur = "opt"
            val = clean_inline(m_inline_opt.group(1))
            for part in re.split(r'[、,，]+', val):
                p = part.strip()
                if p and p.lower() not in EMPTY_VALS:
                    opt_items.append(p)
            continue
        if re.match(r'^[-*•]\s+', st):
            val = clean_inline(re.sub(r'^[-*•]\s+', '', st))
            if not val or val.lower() in EMPTY_VALS:
                continue
            if cur == "opt":
                opt_items.append(val)
            else:
                std_items.append(val)

    if not std_items:
        return None

    return {
        "mode": "list",
        "standard_package": std_items,
        "optional_accessories": opt_items,
        "source_heading": heading_text,
    }


def _load_sec_gate_skip_set() -> set:
    skip_list_path = os.environ.get("SEC_GATE_SKIP_FILE", "").strip()
    if skip_list_path and Path(skip_list_path).is_file():
        return {
            ln.strip().replace("\\", "/").lstrip("./")
            for ln in Path(skip_list_path).read_text(encoding="utf-8", errors="replace").splitlines()
            if ln.strip()
        }
    return set()


def _should_skip_path(rel_path: str) -> bool:
    low = rel_path.replace("\\", "/").lower()
    if any(seg in low for seg in ("/special/", "/images/", "/img/", "/imgs/")):
        return True
    return False


def push_package_to_wp(ssm, site: str, product_id: int, parsed: dict, md_path: str) -> bool:
    cfg = ssm.SITES[site]
    url = f"{cfg['wp_url'].rstrip('/')}/wp-json/inhand-models/v1/sync-package"
    headers = ssm._wp_headers(site)
    headers["Content-Type"] = "application/json"

    body = {
        "product_id": int(product_id),
        "mode": parsed["mode"],
        "standard_package": parsed.get("standard_package", []),
        "optional_accessories": parsed.get("optional_accessories", []),
        "headers": parsed.get("headers", []),
        "rows": parsed.get("rows", []),
        "source_doc": md_path.replace("\\", "/"),
        "source_heading": parsed.get("source_heading", ""),
    }

    sess = requests.Session()
    if site == "zh" or ".cn" in cfg["wp_url"]:
        sess.trust_env = False

    for attempt in range(1, 4):
        try:
            r = sess.post(url, headers=headers, json=body, timeout=25)
            if r.status_code == 200:
                log(f"  [OK] {site} ID={product_id} mode={parsed['mode']} resp={r.text[:160]}")
                return True
            log(f"  [WARN] attempt {attempt}/3 HTTP {r.status_code}: {r.text[:200]}")
        except Exception as e:
            log(f"  [WARN] attempt {attempt}/3 error: {e}")
        time.sleep(2 * attempt)
    return False


def main():
    ap = argparse.ArgumentParser(description="同步规格书中的标准包装与可选配件到 WordPress（短码元字段）")
    ap.add_argument("--md-path", default="", help="指定单个 md 文件路径")
    ap.add_argument("--repo", default=".", help="documents 仓库根目录")
    ap.add_argument("--git-ref", default="", help="可选：从指定 git ref（如 origin/master）读取")
    ap.add_argument("--dry-run", action="store_true", help="仅解析与定位，不写入线上")
    args = ap.parse_args()

    # 同目录复用 sync_standard_models.py（CI 线上位于 auto-import/scripts/）
    script_dir = str(Path(__file__).resolve().parent)
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    try:
        import sync_standard_models as ssm
    except ImportError:
        ssm = None

    if args.md_path:
        files = [args.md_path.replace("\\", "/").lstrip("./")]
    else:
        if not ssm:
            log("未找到同目录 sync_standard_models.py，请指定 --md-path")
            sys.exit(1)
        files = ssm.get_changed_datasheet_files()

    if not files:
        log("本次无变更的 Datasheets md 文件，跳过。")
        return

    sec_skip = _load_sec_gate_skip_set()
    failed = 0
    synced = 0

    for rel in files:
        norm = rel.replace("\\", "/").lstrip("./")
        if _should_skip_path(norm):
            log(f"跳过隔离/图片目录文件: {norm}")
            continue
        if norm in sec_skip:
            log(f"安全守门已标记跳过: {norm}")
            continue

        fp = Path(args.repo) / norm
        if args.git_ref:
            text = subprocess.run(
                ["git", "-c", "core.quotepath=false", "-C", args.repo, "show", f"{args.git_ref}:{norm}"],
                capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
            ).stdout
        elif fp.exists():
            text = fp.read_text(encoding="utf-8", errors="replace")
        else:
            log(f"文件不存在，跳过: {norm}")
            continue

        parsed = parse_package_from_markdown(text)
        if not parsed:
            log(f"未检测到标准包装章节，跳过（保持原静态内容）: {norm}")
            continue

        if args.dry_run and not ssm:
            print(json.dumps(parsed, ensure_ascii=False, indent=2))
            continue

        if not ssm:
            log("缺少 sync_standard_models.py 无法定位产品并写入，退出。")
            sys.exit(1)

        info = ssm.parse_path(norm)
        if not info:
            log(f"路径不匹配 docs/{{zh|en}}/{{product}}/Datasheets/...，跳过: {norm}")
            continue

        site = info.get("site") or info.get("lang")
        prod_name = info.get("product") or info.get("product_name")
        prod = ssm.find_product_by_name(
            prod_name, site, md_content=text, subdir=info.get("subdir", ""), file_path=norm
        )
        if not prod:
            log(f"未匹配到官网产品页，跳过: {norm}")
            continue

        log(f"命中 {site} 产品 ID={prod['id']} ({prod['name']}) ← {norm} [mode={parsed['mode']}]")
        if args.dry_run:
            log(f"  [DRY-RUN] std={len(parsed.get('standard_package', []))} opt={len(parsed.get('optional_accessories', []))} rows={len(parsed.get('rows', []))}")
            continue

        if push_package_to_wp(ssm, site, prod["id"], parsed, norm):
            synced += 1
        else:
            failed += 1

    log(f"完成：synced={synced}, failed={failed}")
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
