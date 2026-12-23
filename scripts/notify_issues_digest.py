#!/usr/bin/env python3
"""工作日 10:00 按产品经理团队拆分的 GitHub Issues SMTP 汇总邮件（纯标准库）。

核心设计：
  - 仅在工作日（周一~周五）北京时间 10:00 触发，彻底消除非工作时间/周末邮件打扰；
  - 周一自动回溯 72 小时（覆盖周五 10:00 至周一 10:00 全部新增），周二~周五回溯 24 小时；
  - 按 `series:*` 标签对照私密配置 `ISSUE_OWNERS_JSON` 路由到对应产品经理团队（支持 1 系列多人团队、1 人多系列合并去重）；
  - 每位产品经理每天最多只收 1 封合并后的汇总邮件（附「一键查看名下全部待处理工单」GitHub 筛选链接）；
  - 另发 1 封总览与未归属兜底清单给管理员邮箱；
  - 支持 `--mode init-summary` 用于上线首日给各位 PM 发 1 封存量待办总览邮件。

ISSUE_OWNERS_JSON 示例（存入 GitHub Secrets，绝不打印原文）：
{
  "members": {
    "蔡鹏": { "email": "caipeng@inhand.com.cn" },
    "白云飞": { "email": "baiyunfei@inhand.com.cn" },
    "陈健": { "email": "chenjian@inhand.com.cn" }
  },
  "series": {
    "EC": ["蔡鹏"],
    "IR": ["白云飞"],
    "InCloud Manager": ["白云飞", "陈健"]
  },
  "admin_emails": ["admin@inhand.com.cn"]
}
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import os
import re
import smtplib
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

BJT = timezone(timedelta(hours=8))
DEFAULT_REPO = "inhandnet/documents"
SKIP_LABELS = {"eol-sync", "ops-alert", "no-triage"}

ACTION_META = {
    "直接修改": {"bg": "#d93f0b", "fg": "#ffffff", "desc": "错处明确，直接修改文档即可"},
    "核实参数": {"bg": "#b45309", "fg": "#ffffff", "desc": "资料前后或中英文打架，请确认准数后修改"},
    "回复即可": {"bg": "#7057ff", "fg": "#ffffff", "desc": "无需改规格书，在评论区回复支持/不支持/对外口径即可关单"},
    "补充资料": {"bg": "#1d76db", "fg": "#ffffff", "desc": "缺常规参数、型号、证书或配置说明，按排期补充"},
    "待关闭":   {"bg": "#6e7781", "fg": "#ffffff", "desc": "疑似重复、停产、误报、过细参数或内部信息，请管理员复核关闭"},
}
PM_ACTION_ORDER = ("直接修改", "核实参数", "回复即可", "补充资料")


def _gh_get_issues(repo: str, token: str, params: dict) -> list[dict]:
    items: list[dict] = []
    page = 1
    while True:
        p = dict(params)
        p["per_page"] = 100
        p["page"] = page
        q = urllib.parse.urlencode(p)
        url = f"https://api.github.com/repos/{repo}/issues?{q}"
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "inhand-workday-digest/3.0",
            },
        )
        batch = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    batch = json.load(resp)
                break
            except (urllib.error.URLError, ssl.SSLError, TimeoutError) as exc:
                if attempt < 3:
                    time.sleep(1.5 * (attempt + 1))
                else:
                    raise exc
        if not batch:
            break
        for it in batch:
            if "pull_request" in it:
                continue
            lbs = {str(lb.get("name") or "") for lb in (it.get("labels") or [])}
            if lbs & SKIP_LABELS:
                continue
            items.append(it)
        if len(batch) < 100:
            break
        page += 1
    return items


def fetch_open_issues(repo: str, token: str) -> list[dict]:
    return _gh_get_issues(repo, token, {"state": "open", "sort": "created", "direction": "desc"})


def fetch_closed_since(repo: str, token: str, since_utc: datetime) -> list[dict]:
    since_iso = since_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    raw = _gh_get_issues(repo, token, {"state": "closed", "since": since_iso, "sort": "updated", "direction": "desc"})
    out = []
    for it in raw:
        closed_at = str(it.get("closed_at") or "")
        if not closed_at:
            continue
        try:
            cdt = datetime.fromisoformat(closed_at.replace("Z", "+00:00"))
            if cdt >= since_utc:
                out.append(it)
        except Exception:
            continue
    return out


def _is_valid_email(addr: str) -> bool:
    s = addr.strip()
    if not s or not s.isascii():
        return False
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", s))


def parse_owners_config(raw: str, env_notify_to: str) -> tuple[dict[str, dict], dict[str, list[str]], list[str]]:
    """解析 ISSUE_OWNERS_JSON，返回:
      - members: key(member_id) -> {"name": str, "email": str}
      - series_to_members: norm_series_key -> [member_id, ...]
      - admin_emails: [email, ...]
    """
    members: dict[str, dict] = {}
    series_to_members: dict[str, list[str]] = {}
    admin_emails: list[str] = []

    cfg = {}
    if raw.strip():
        try:
            loaded = json.loads(raw)
            if isinstance(loaded, dict):
                cfg = loaded
        except ValueError:
            print("[WARN] ISSUE_OWNERS_JSON is not valid JSON.")

    # 1. 解析 members
    raw_members = cfg.get("members") or {}
    if isinstance(raw_members, dict):
        for name, info in raw_members.items():
            key = str(name).strip()
            if not key:
                continue
            if isinstance(info, str) and _is_valid_email(info):
                members[key] = {"name": key, "email": info.strip()}
            elif isinstance(info, dict):
                em = str(info.get("email") or "").strip()
                disp = str(info.get("name") or key).strip()
                if _is_valid_email(em):
                    members[key] = {"name": disp, "email": em}

    # 2. 解析 series -> 成员列表（同时兼容直接写邮箱）
    raw_series = cfg.get("series") or {}
    if isinstance(raw_series, dict):
        for s_name, vals in raw_series.items():
            sk = _norm_series_key(str(s_name))
            if not sk:
                continue
            arr = vals if isinstance(vals, list) else ([vals] if isinstance(vals, str) else [])
            resolved: list[str] = []
            for v in arr:
                vs = str(v).strip()
                if not vs:
                    continue
                if vs in members:
                    resolved.append(vs)
                elif _is_valid_email(vs):
                    members.setdefault(vs, {"name": vs.split("@")[0], "email": vs})
                    resolved.append(vs)
            if resolved:
                series_to_members[sk] = list(dict.fromkeys(resolved))

    # 3. 管理员邮箱（优先配置中的 admin_emails，兜底 NOTIFY_TO）
    raw_admins = cfg.get("admin_emails") or cfg.get("fallback_emails") or []
    if isinstance(raw_admins, str):
        raw_admins = [x.strip() for x in raw_admins.split(",") if x.strip()]
    for a in raw_admins:
        if isinstance(a, str) and _is_valid_email(a):
            admin_emails.append(a.strip())
    if not admin_emails and env_notify_to.strip():
        for a in env_notify_to.split(","):
            if _is_valid_email(a):
                admin_emails.append(a.strip())
    admin_emails = list(dict.fromkeys(admin_emails))

    return members, series_to_members, admin_emails


def _norm_series_key(name: str) -> str:
    s = name.strip()
    if s.lower().startswith("series:"):
        s = s[7:].strip()
    return re.sub(r"[\s_\-]+", "", s.lower())


def extract_issue_series(issue: dict) -> list[str]:
    out = []
    for lb in issue.get("labels") or []:
        n = str(lb.get("name") or "")
        if n.startswith("series:") and len(n) > 7:
            out.append(n[7:].strip())
    return out


def extract_issue_types(issue: dict) -> list[str]:
    lbs = {str(lb.get("name") or "") for lb in (issue.get("labels") or [])}
    out = []
    if "type:补资料" in lbs or "type:doc-gap" in lbs:
        out.append("补资料")
    if "type:修Bug" in lbs or "type:doc-bug" in lbs:
        out.append("修Bug")
    return out or ["待分类"]


def extract_issue_action(issue: dict, meta_map: dict[str, dict] | None = None) -> str:
    lbs = {str(lb.get("name") or "") for lb in (issue.get("labels") or [])}
    for act in ("直接修改", "核实参数", "回复即可", "补充资料", "待关闭"):
        if act in lbs:
            return act
    if meta_map:
        m = meta_map.get(str(issue.get("number"))) or {}
        act = str(m.get("action") or "").strip()
        if act in ACTION_META:
            return act
    return "核实参数" if "修Bug" in extract_issue_types(issue) else "补充资料"


def render_action_badge(action: str) -> str:
    info = ACTION_META.get(action, {"bg": "#6e7781", "fg": "#ffffff"})
    return (
        f'<span style="display:inline-block;padding:2px 7px;border-radius:10px;'
        f'background:{info["bg"]};color:{info["fg"]};font-size:12px;white-space:nowrap">{html_lib.escape(action)}</span>'
    )


def build_filter_url(repo: str, series_list: list[str], extra_label: str = "") -> str:
    extra = f' label:"{extra_label}"' if extra_label else ""
    if not series_list:
        q = f"is:issue is:open{extra}"
        return f"https://github.com/{repo}/issues?{urllib.parse.urlencode({'q': q})}"
    parts = [f'"series:{s}"' if " " in s else f"series:{s}" for s in sorted(set(series_list), key=str.lower)]
    q = f"is:issue is:open label:{','.join(parts)}{extra}"
    encoded = urllib.parse.urlencode({"q": q})
    if len(encoded) > 1500:
        return f"https://github.com/{repo}/issues?{urllib.parse.urlencode({'q': f'is:issue is:open{extra}'})}"
    return f"https://github.com/{repo}/issues?{encoded}"


def render_type_badges(types: list[str]) -> str:
    badges = []
    for t in types:
        if t == "补资料":
            bg, fg = "#1d76db", "#ffffff"
        elif t == "修Bug":
            bg, fg = "#d93f0b", "#ffffff"
        else:
            bg, fg = "#6e7781", "#ffffff"
        badges.append(
            f'<span style="display:inline-block;padding:2px 7px;border-radius:10px;'
            f'background:{bg};color:{fg};font-size:12px;margin-right:4px;white-space:nowrap">{html_lib.escape(t)}</span>'
        )
    return "".join(badges)


def format_bjt(iso_str: str) -> str:
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00")).astimezone(BJT)
        return dt.strftime("%m-%d %H:%M")
    except Exception:
        return iso_str[:16].replace("T", " ")


def render_issue_table(
    issues: list[dict],
    show_owner_hint: dict[int, str] | None = None,
    meta_map: dict[str, dict] | None = None,
    show_action_col: bool = True,
) -> str:
    rows = []
    for it in issues:
        num = it["number"]
        title = html_lib.escape(str(it.get("title") or ""))
        url = html_lib.escape(str(it.get("html_url") or ""))
        series_list = extract_issue_series(it)
        series_html = " ".join(
            f'<span style="display:inline-block;padding:1px 6px;border-radius:8px;background:#dbeafe;'
            f'color:#1e40af;font-size:12px;margin:1px 2px;white-space:nowrap">{html_lib.escape(s)}</span>'
            for s in series_list
        ) or '<span style="color:#999">未归属</span>'
        action = extract_issue_action(it, meta_map)
        action_td = f'<td style="white-space:nowrap">{render_action_badge(action)}</td>' if show_action_col else ""
        todo_txt = str(((meta_map or {}).get(str(num)) or {}).get("todo") or "").strip()
        todo_html = (
            f'<div style="margin-top:3px;color:#57606a;font-size:12px">👉 {html_lib.escape(todo_txt)}</div>'
            if todo_txt else ""
        )
        created = format_bjt(str(it.get("created_at") or ""))
        extra_td = f"<td>{html_lib.escape(show_owner_hint.get(num, '未配置'))}</td>" if show_owner_hint is not None else ""
        rows.append(
            f"<tr>"
            f'<td style="white-space:nowrap;text-align:center"><a href="{url}" style="color:#0969da;text-decoration:none;font-weight:bold">#{num}</a></td>'
            f"{action_td}"
            f"<td>{series_html}</td>"
            f'<td><a href="{url}" style="color:#1f2328;text-decoration:none;font-weight:500">{title}</a>{todo_html}</td>'
            f"{extra_td}"
            f'<td style="white-space:nowrap;color:#656d76">{created}</td>'
            f"</tr>"
        )
    action_th = "<th>处理方式</th>" if show_action_col else ""
    owner_th = "<th>归口团队</th>" if show_owner_hint is not None else ""
    return (
        '<table border="1" cellpadding="7" cellspacing="0" '
        'style="border-collapse:collapse;border-color:#d0d7de;width:100%;font-size:13px;line-height:1.5">'
        '<tr style="background:#f6f8fa;color:#1f2328;text-align:left">'
        f"<th>#</th>{action_th}<th>产品系列</th><th>工单标题（点击直达）</th>{owner_th}<th>创建时间</th>"
        "</tr>"
        + "".join(rows)
        + "</table>"
    )


def _render_dashboard_card(
    repo: str,
    pm_series_names: list[str],
    yesterday_cnt: int,
    week_new_cnt: int,
    week_closed_cnt: int,
    total_open: int,
    open_by_action: dict[str, int],
    is_friday: bool,
) -> str:
    action_links = []
    for act in PM_ACTION_ORDER:
        cnt = open_by_action.get(act, 0)
        info = ACTION_META[act]
        u = html_lib.escape(build_filter_url(repo, pm_series_names, extra_label=act))
        action_links.append(
            f'<a href="{u}" style="text-decoration:none;color:{info["bg"]};font-weight:bold;white-space:nowrap">'
            f'{html_lib.escape(act)} ({cnt})</a>'
        )
    action_bar = ' <span style="color:#d0d7de">|</span> '.join(action_links)
    first_col_title = "本周新增" if is_friday else "昨日新增"
    first_col_val = f"{week_new_cnt} 条" if is_friday else f"{yesterday_cnt} 条"
    second_col_title = "本周已关闭" if is_friday else "本周进度"
    second_col_val = (
        f'<span style="color:#1f883d">{week_closed_cnt} 条</span>'
        if is_friday
        else f'新增 {week_new_cnt} / <span style="color:#1f883d">已关 {week_closed_cnt}</span>'
    )
    return f"""\
<table cellpadding="10" cellspacing="0" style="border-collapse:collapse;width:100%;margin:12px 0;background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px">
  <tr>
    <td style="width:22%;border-right:1px solid #d0d7de;vertical-align:top">
      <div style="font-size:12px;color:#57606a">{first_col_title}</div>
      <div style="font-size:20px;font-weight:bold;color:#1f2328;margin-top:4px">{first_col_val}</div>
    </td>
    <td style="width:26%;border-right:1px solid #d0d7de;vertical-align:top">
      <div style="font-size:12px;color:#57606a">{second_col_title}</div>
      <div style="font-size:18px;font-weight:bold;color:#1f2328;margin-top:4px">{second_col_val}</div>
    </td>
    <td style="vertical-align:top">
      <div style="font-size:12px;color:#57606a">当前未解决总览（共 <b>{total_open}</b> 条，点击直达对应筛选）</div>
      <div style="font-size:13px;margin-top:6px;line-height:1.8">{action_bar}</div>
    </td>
  </tr>
</table>"""


def _render_grouped_sections(issues: list[dict], meta_map: dict[str, dict] | None) -> str:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for it in issues:
        act = extract_issue_action(it, meta_map)
        if act not in PM_ACTION_ORDER:
            act = "补充资料"
        grouped[act].append(it)
    sections_html = []
    for act in PM_ACTION_ORDER:
        items = grouped.get(act)
        if not items:
            continue
        info = ACTION_META[act]
        sections_html.append(
            f'<div style="margin-top:16px">'
            f'<div style="margin-bottom:6px;font-size:14px">'
            f'{render_action_badge(act)} '
            f'<b>（{len(items)} 条）</b> '
            f'<span style="color:#57606a;font-size:12px">— {html_lib.escape(info["desc"])}</span>'
            f'</div>'
            f'{render_issue_table(items, meta_map=meta_map, show_action_col=False)}'
            f'</div>'
        )
    return "".join(sections_html)


def render_pm_email(
    repo: str,
    member_name: str,
    new_issues: list[dict],
    total_open_for_pm: int,
    pm_series_names: list[str],
    window_desc: str,
    is_init: bool,
    meta_map: dict[str, dict] | None = None,
    week_new_cnt: int = 0,
    week_closed_cnt: int = 0,
    open_by_action: dict[str, int] | None = None,
    is_friday: bool = False,
    friday_week_open: list[dict] | None = None,
    friday_quick_wins: list[dict] | None = None,
) -> tuple[str, str]:
    today = datetime.now(BJT).strftime("%Y-%m-%d")
    open_by_action = open_by_action or {}
    filter_url = html_lib.escape(build_filter_url(repo, pm_series_names))

    dashboard_html = _render_dashboard_card(
        repo, pm_series_names, len(new_issues), week_new_cnt, week_closed_cnt,
        total_open_for_pm, open_by_action, is_friday=is_friday,
    )

    if is_init:
        subject = f"[文档工单] {member_name} 负责系列存量待处理总览（共 {len(new_issues)} 条）— {today}"
        headline = f"<b>{html_lib.escape(member_name)}</b> 您好，以下为您负责产品系列当前的 <b>{len(new_issues)}</b> 条存量待处理文档工单："
        main_html = _render_grouped_sections(new_issues, meta_map)
    elif is_friday:
        subject = f"[文档工单-周五盘点] 本周新增 {week_new_cnt} / 已关 {week_closed_cnt}，名下待处理 {total_open_for_pm} 条 — {today}"
        headline = (
            f"<b>{html_lib.escape(member_name)}</b> 您好，本周产品文档工单盘点如下"
            f"（本周新增 <b>{week_new_cnt}</b> 条、已关闭 <b>{week_closed_cnt}</b> 条，当前名下累计未解决 <b>{total_open_for_pm}</b> 条）："
        )
        blocks = []
        wk_open = friday_week_open or []
        if wk_open:
            shown_wk = wk_open[:8]
            more_hint = f'（仅展示最新 8 条，完整列表请点上方按钮查看）' if len(wk_open) > 8 else ""
            blocks.append(
                f'<h3 style="margin:18px 0 6px;font-size:15px">一、本周新增尚未关闭（{len(wk_open)} 条）'
                f'<span style="font-weight:normal;font-size:12px;color:#57606a">{more_hint}</span></h3>'
                + _render_grouped_sections(shown_wk, meta_map)
            )
        qw = friday_quick_wins or []
        if qw:
            blocks.append(
                f'<h3 style="margin:20px 0 6px;font-size:15px">二、存量「速通单」推荐（{len(qw)} 条，1~2 分钟即可顺手清库存）</h3>'
                f'<p style="margin:2px 0 8px;color:#57606a;font-size:12px">优先从存量中挑出「直接修改」与「回复即可」类工单，改完或评论区回一句对外口径即可直接关单：</p>'
                + render_issue_table(qw, meta_map=meta_map, show_action_col=True)
            )
        if not blocks:
            blocks.append(
                '<p style="margin:14px 0;color:#57606a">本周新增已全部清零，其余历史存量工单可点击下方按钮按分类筛选跟进。</p>'
            )
        main_html = "".join(blocks)
    else:
        subject = f"[文档工单] {window_desc}新增待处理 {len(new_issues)} 条 — {today}"
        headline = (
            f"<b>{html_lib.escape(member_name)}</b> 您好，{html_lib.escape(window_desc)}您负责的产品系列共新增 "
            f"<b>{len(new_issues)}</b> 条文档工单："
        )
        main_html = _render_grouped_sections(new_issues, meta_map)

    body = f"""\
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:14px;color:#1f2328;max-width:960px">
<p>{headline}</p>
{dashboard_html}
<p style="margin:12px 0">
  <a href="{filter_url}" style="display:inline-block;padding:8px 16px;background:#1f883d;color:#ffffff;text-decoration:none;border-radius:6px;font-weight:bold">
    一键查看我团队全部待处理工单（{total_open_for_pm} 条）
  </a>
</p>
{main_html}
<p style="margin-top:16px;padding:10px 12px;background:#f6f8fa;border-left:4px solid #0969da;color:#57606a;font-size:12px">
  <b>处理说明：</b>优先处理 <b style="color:#d93f0b">直接修改</b> 和 <b style="color:#b45309">核实参数</b>；标记为 <b style="color:#7057ff">回复即可</b> 的工单无需改规格书，在评论区回复一句对外口径后即可直接关单。周一~四仅在有新增时发快报，周五发 1 封本周盘点与存量速通推荐。
</p>
</body></html>"""
    return subject, body


def render_admin_email(
    repo: str,
    unassigned_new: list[dict],
    to_close_new: list[dict],
    total_open: int,
    window_desc: str,
    meta_map: dict[str, dict] | None = None,
    is_friday: bool = False,
    pm_progress_rows: list[dict] | None = None,
    repo_week_new: int = 0,
    repo_week_closed: int = 0,
) -> tuple[str, str]:
    today = datetime.now(BJT).strftime("%Y-%m-%d")
    parts = []
    if is_friday:
        parts.append(f"全员周进度（本周新增 {repo_week_new} / 已关 {repo_week_closed}）")
    if to_close_new:
        parts.append(f"待审关闭 {len(to_close_new)} 条")
    if unassigned_new:
        parts.append(f"未归属 {len(unassigned_new)} 条")
    subject = f"[文档工单-管理员] {' ｜ '.join(parts)} — {today}"

    blocks = []
    if is_friday and pm_progress_rows is not None:
        trs = []
        for row in pm_progress_rows:
            trs.append(
                f"<tr>"
                f"<td><b>{html_lib.escape(row['name'])}</b></td>"
                f'<td style="text-align:center;font-weight:bold">{row["open_total"]}</td>'
                f'<td style="text-align:center">{row["week_new"]}</td>'
                f'<td style="text-align:center;color:#1f883d;font-weight:bold">{row["week_closed"]}</td>'
                f'<td style="text-align:center;color:#d93f0b">{row["直接修改"]}</td>'
                f'<td style="text-align:center;color:#b45309">{row["核实参数"]}</td>'
                f'<td style="text-align:center;color:#7057ff">{row["回复即可"]}</td>'
                f'<td style="text-align:center;color:#1d76db">{row["补充资料"]}</td>'
                f"</tr>"
            )
        blocks.append(
            f'<h3 style="margin:14px 0 6px;font-size:15px">全员本周处理进度总览（仅发管理员，未抄送 PM）</h3>'
            f'<p style="margin:4px 0 8px;color:#57606a;font-size:13px">仓库当前累计 open 共 <b>{total_open}</b> 条；本周全库新增 <b>{repo_week_new}</b> 条、已关闭 <b>{repo_week_closed}</b> 条（按成员名下归属统计，多人同系列会有共用计数）：</p>'
            '<table border="1" cellpadding="7" cellspacing="0" '
            'style="border-collapse:collapse;border-color:#d0d7de;width:100%;font-size:13px;line-height:1.5">'
            '<tr style="background:#f6f8fa;color:#1f2328;text-align:center">'
            '<th style="text-align:left">负责人</th><th>当前未解决</th><th>本周新增</th><th>本周已关</th>'
            '<th>直接修改</th><th>核实参数</th><th>回复即可</th><th>补充资料</th></tr>'
            + "".join(trs)
            + "</table>"
        )
    if to_close_new:
        blocks.append(
            f'<h3 style="margin:18px 0 6px;font-size:15px">AI 拦截的「待关闭」工单（{len(to_close_new)} 条，未打扰 PM）</h3>'
            f'<p style="margin:4px 0 8px;color:#57606a;font-size:13px">疑似重复、停产、误报、过细参数或内部敏感信息，请复核后直接关闭或改标流转：</p>'
            f'{render_issue_table(to_close_new, meta_map=meta_map, show_action_col=True)}'
        )
    if unassigned_new:
        blocks.append(
            f'<h3 style="margin:18px 0 6px;font-size:15px">未匹配负责人的兜底工单（{len(unassigned_new)} 条）</h3>'
            f'<p style="margin:4px 0 8px;color:#57606a;font-size:13px">未识别系列或该系列尚未配置负责人，请人工补充 <code>series:*</code> 标签或更新分工表：</p>'
            f'{render_issue_table(unassigned_new, meta_map=meta_map, show_action_col=True)}'
        )

    body = f"""\
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:14px;color:#1f2328;max-width:960px">
<p>您好，以下是 {html_lib.escape(window_desc)} 的管理员文档工单汇总：</p>
{''.join(blocks)}
<p style="margin-top:14px;color:#656d76;font-size:12px">周一~四仅在出现「待关闭」或「未归属」工单时发此提醒；每周五 10:00 附带全员本周进度总览。</p>
</body></html>"""
    return subject, body


def send_mail(host: str, port: int, user: str, password: str, to_addrs: list[str], subject: str, html_body: str) -> None:
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = ", ".join(to_addrs)
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    if port == 465:
        ctx = ssl.create_default_context()
        with smtplib.SMTP_SSL(host, port, context=ctx, timeout=30) as s:
            s.login(user, password)
            s.sendmail(user, to_addrs, msg.as_string())
    else:
        with smtplib.SMTP(host, port, timeout=30) as s:
            s.starttls(context=ssl.create_default_context())
            s.login(user, password)
            s.sendmail(user, to_addrs, msg.as_string())


def main() -> int:
    ap = argparse.ArgumentParser(description="Workday 10:00 per-PM consolidated GitHub Issues SMTP digest.")
    ap.add_argument("--mode", choices=("daily", "friday-review", "init-summary"), default="daily", help="daily=工作日自动(周一~四快报/周五盘点); friday-review=强制周五盘点; init-summary=存量总览")
    ap.add_argument("--since-hours", type=int, default=0, help="手动指定回溯小时数（0 表示自动：周一 72h / 周二~五 24h）")
    ap.add_argument("--meta-in", default="", help="可选：读取 triage_issue.py --meta-out 产出的 JSON（含一句话待办）")
    ap.add_argument("--dry-run", action="store_true", help="仅演练统计，不实际发送邮件")
    args = ap.parse_args()

    meta_map: dict[str, dict] = {}
    if args.meta_in and os.path.isfile(args.meta_in):
        try:
            with open(args.meta_in, "r", encoding="utf-8") as mf:
                loaded_m = json.load(mf)
                if isinstance(loaded_m, dict):
                    meta_map = loaded_m
        except Exception as exc:
            print(f"[WARN] Failed to load meta-in {args.meta_in}: {exc}")

    repo = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO).strip() or DEFAULT_REPO
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("[ERROR] GITHUB_TOKEN is required.", file=sys.stderr)
        return 1

    now_bjt = datetime.now(BJT)
    is_init = (args.mode == "init-summary")
    is_friday = (args.mode == "friday-review") or (args.mode == "daily" and now_bjt.weekday() == 4)

    if args.since_hours > 0:
        lookback_hours = args.since_hours
        window_desc = f"近 {lookback_hours} 小时"
    elif now_bjt.weekday() == 0:
        lookback_hours = 72
        window_desc = "上个工作日及周末"
    else:
        lookback_hours = 24
        window_desc = "昨日"

    cutoff_utc = datetime.now(timezone.utc) - timedelta(hours=lookback_hours)
    week_start_bjt = (now_bjt - timedelta(days=now_bjt.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    week_start_utc = week_start_bjt.astimezone(timezone.utc)

    all_open = fetch_open_issues(repo, token)
    week_closed_issues = fetch_closed_since(repo, token, week_start_utc)

    def _parse_created(it: dict) -> datetime | None:
        try:
            return datetime.fromisoformat(str(it["created_at"]).replace("Z", "+00:00"))
        except Exception:
            return None

    if is_init:
        target_issues = list(all_open)
        window_desc = "全部存量"
    else:
        target_issues = [it for it in all_open if (dt := _parse_created(it)) and dt >= cutoff_utc]

    if is_friday:
        window_desc = "本周"

    print(
        f"[INFO] mode={args.mode} | is_friday={is_friday} | open_total={len(all_open)} | "
        f"target_new={len(target_issues)} | week_closed={len(week_closed_issues)} | lookback={lookback_hours}h"
    )
    if not is_friday and not target_issues:
        print("[INFO] No new issues in window (non-Friday); nothing to send.")
        return 0

    owners_raw = os.environ.get("ISSUE_OWNERS_JSON", "")
    notify_to_env = os.environ.get("NOTIFY_TO", "")
    members, series_to_members, admin_emails = parse_owners_config(owners_raw, notify_to_env)

    # 统计每位成员名下的系列、全部 open、按动作拆分、本周新增 open、本周已关
    member_series_names: dict[str, set[str]] = defaultdict(set)
    member_open_issues: dict[str, list[dict]] = defaultdict(list)
    member_open_seen: dict[str, set[int]] = defaultdict(set)
    member_open_by_action: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    member_week_new_ids: dict[str, set[int]] = defaultdict(set)
    member_week_open_list: dict[str, list[dict]] = defaultdict(list)
    member_week_closed_ids: dict[str, set[int]] = defaultdict(set)

    repo_week_new_ids: set[int] = set()
    for it in all_open:
        num = it["number"]
        act = extract_issue_action(it, meta_map)
        cdt = _parse_created(it)
        in_week = bool(cdt and cdt >= week_start_utc)
        if in_week and act != "待关闭":
            repo_week_new_ids.add(num)
        for s in extract_issue_series(it):
            for mid in series_to_members.get(_norm_series_key(s), []):
                member_series_names[mid].add(s)
                if act == "待关闭":
                    continue
                if num not in member_open_seen[mid]:
                    member_open_seen[mid].add(num)
                    member_open_issues[mid].append(it)
                    bucket_act = act if act in PM_ACTION_ORDER else "补充资料"
                    member_open_by_action[mid][bucket_act] += 1
                    if in_week:
                        member_week_new_ids[mid].add(num)
                        member_week_open_list[mid].append(it)

    for it in week_closed_issues:
        num = it["number"]
        cdt = _parse_created(it)
        in_week = bool(cdt and cdt >= week_start_utc)
        if in_week:
            repo_week_new_ids.add(num)
        for s in extract_issue_series(it):
            for mid in series_to_members.get(_norm_series_key(s), []):
                member_week_closed_ids[mid].add(num)
                if in_week:
                    member_week_new_ids[mid].add(num)

    # 昨日新增归组 + 拦截「待关闭」
    member_buckets: dict[str, list[dict]] = defaultdict(list)
    member_seen_nums: dict[str, set[int]] = defaultdict(set)
    unassigned: list[dict] = []
    to_close: list[dict] = []

    for it in target_issues:
        num = it["number"]
        act = extract_issue_action(it, meta_map)
        if act == "待关闭":
            to_close.append(it)
            continue
        matched_mids: list[str] = []
        for s in extract_issue_series(it):
            for mid in series_to_members.get(_norm_series_key(s), []):
                if mid not in matched_mids:
                    matched_mids.append(mid)
        if not matched_mids:
            unassigned.append(it)
        else:
            for mid in matched_mids:
                if num not in member_seen_nums[mid]:
                    member_seen_nums[mid].add(num)
                    member_buckets[mid].append(it)

    # 确定本次要发信的 PM 列表：周一~四仅发有昨日新增者；周五发所有名下仍有 open 工单者
    if is_friday:
        target_mids = [mid for mid in members if member_open_issues.get(mid)]
    else:
        target_mids = list(member_buckets.keys())

    # 周五管理员全员进度表数据
    pm_progress_rows: list[dict] = []
    if is_friday:
        for mid, info in members.items():
            pm_progress_rows.append({
                "name": info["name"],
                "open_total": len(member_open_issues.get(mid, [])),
                "week_new": len(member_week_new_ids.get(mid, set())),
                "week_closed": len(member_week_closed_ids.get(mid, set())),
                "直接修改": member_open_by_action[mid].get("直接修改", 0),
                "核实参数": member_open_by_action[mid].get("核实参数", 0),
                "回复即可": member_open_by_action[mid].get("回复即可", 0),
                "补充资料": member_open_by_action[mid].get("补充资料", 0),
            })
        pm_progress_rows.sort(key=lambda r: (-r["open_total"], -r["week_new"], r["name"]))

    def _pick_quick_wins(mid: str) -> list[dict]:
        wk_nums = {i["number"] for i in member_week_open_list.get(mid, [])}
        cands = [
            i for i in member_open_issues.get(mid, [])
            if i["number"] not in wk_nums and extract_issue_action(i, meta_map) in ("直接修改", "回复即可")
        ]
        # 优先「回复即可」（1分钟能关）和「直接修改」
        cands.sort(key=lambda i: (0 if extract_issue_action(i, meta_map) == "回复即可" else 1, -i["number"]))
        return cands[:5]

    print(
        f"[INFO] Target PMs={len(target_mids)}, to_close={len(to_close)}, "
        f"unassigned={len(unassigned)}, admins={len(admin_emails)}"
    )

    host = os.environ.get("SMTP_HOST", "").strip()
    port = int(os.environ.get("SMTP_PORT", "465").strip() or "465")
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()
    need_admin = bool(admin_emails and (is_friday or unassigned or to_close))

    if args.dry_run:
        for mid in target_mids:
            mname = members[mid]["name"]
            bucket = member_buckets.get(mid, [])
            subj, _ = render_pm_email(
                repo, mname, bucket, len(member_open_issues[mid]),
                sorted(member_series_names[mid]), window_desc, is_init, meta_map=meta_map,
                week_new_cnt=len(member_week_new_ids[mid]),
                week_closed_cnt=len(member_week_closed_ids[mid]),
                open_by_action=dict(member_open_by_action[mid]),
                is_friday=is_friday,
                friday_week_open=member_week_open_list.get(mid, []),
                friday_quick_wins=_pick_quick_wins(mid) if is_friday else [],
            )
            print(
                f"  [DRY-RUN PM] {mname}: new={len(bucket)} | wk_new={len(member_week_new_ids[mid])} | "
                f"wk_closed={len(member_week_closed_ids[mid])} | open={len(member_open_issues[mid])} | subj={subj}"
            )
        if need_admin:
            subj_a, _ = render_admin_email(
                repo, unassigned, to_close, len(all_open), window_desc, meta_map=meta_map,
                is_friday=is_friday, pm_progress_rows=pm_progress_rows if is_friday else None,
                repo_week_new=len(repo_week_new_ids), repo_week_closed=len(week_closed_issues),
            )
            print(f"  [DRY-RUN ADMIN] {len(admin_emails)} recipient(s) | friday={is_friday} | to_close={len(to_close)} | unassigned={len(unassigned)} | subj={subj_a}")
        else:
            print("  [DRY-RUN ADMIN] skipped (non-Friday & 0 to_close & 0 unassigned)")
        return 0

    if not (host and user and password):
        print("[WARN] SMTP credentials not configured; skipping email delivery cleanly.")
        return 0

    sent_pms = 0
    for mid in target_mids:
        info = members.get(mid)
        if not info or not info.get("email"):
            continue
        subj, html_body = render_pm_email(
            repo, info["name"], member_buckets.get(mid, []), len(member_open_issues[mid]),
            sorted(member_series_names[mid]), window_desc, is_init, meta_map=meta_map,
            week_new_cnt=len(member_week_new_ids[mid]),
            week_closed_cnt=len(member_week_closed_ids[mid]),
            open_by_action=dict(member_open_by_action[mid]),
            is_friday=is_friday,
            friday_week_open=member_week_open_list.get(mid, []),
            friday_quick_wins=_pick_quick_wins(mid) if is_friday else [],
        )
        send_mail(host, port, user, password, [info["email"]], subj, html_body)
        sent_pms += 1

    sent_admin = 0
    if need_admin:
        subj_a, html_a = render_admin_email(
            repo, unassigned, to_close, len(all_open), window_desc, meta_map=meta_map,
            is_friday=is_friday, pm_progress_rows=pm_progress_rows if is_friday else None,
            repo_week_new=len(repo_week_new_ids), repo_week_closed=len(week_closed_issues),
        )
        send_mail(host, port, user, password, admin_emails, subj_a, html_a)
        sent_admin = 1

    print(
        f"[DONE] Sent digest emails: pm_emails={sent_pms}, admin_email={sent_admin} "
        f"(friday={is_friday}, to_close={len(to_close)}, unassigned={len(unassigned)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
