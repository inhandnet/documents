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


def fetch_open_issues(repo: str, token: str) -> list[dict]:
    items: list[dict] = []
    page = 1
    while True:
        q = urllib.parse.urlencode({"state": "open", "per_page": 100, "page": page, "sort": "created", "direction": "desc"})
        url = f"https://api.github.com/repos/{repo}/issues?{q}"
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "inhand-workday-digest/2.0",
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


def build_filter_url(repo: str, series_list: list[str]) -> str:
    if not series_list:
        return f"https://github.com/{repo}/issues?q=is%3Aissue+is%3Aopen"
    # GitHub Issues 支持 label:"series:A","series:B" 的 OR 筛选语法
    parts = [f'"series:{s}"' if " " in s else f"series:{s}" for s in sorted(set(series_list), key=str.lower)]
    q = f"is:issue is:open label:{','.join(parts)}"
    # 防止超长 URL 截断（若超 1500 字符退回到 open 总表）
    encoded = urllib.parse.urlencode({"q": q})
    if len(encoded) > 1500:
        return f"https://github.com/{repo}/issues?q=is%3Aissue+is%3Aopen"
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


def render_issue_table(issues: list[dict], show_owner_hint: dict[int, str] | None = None) -> str:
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
        type_html = render_type_badges(extract_issue_types(it))
        created = format_bjt(str(it.get("created_at") or ""))
        extra_td = f"<td>{html_lib.escape(show_owner_hint.get(num, '未配置'))}</td>" if show_owner_hint is not None else ""
        rows.append(
            f"<tr>"
            f'<td style="white-space:nowrap;text-align:center"><a href="{url}" style="color:#0969da;text-decoration:none;font-weight:bold">#{num}</a></td>'
            f'<td style="white-space:nowrap">{type_html}</td>'
            f"<td>{series_html}</td>"
            f'<td><a href="{url}" style="color:#1f2328;text-decoration:none">{title}</a></td>'
            f"{extra_td}"
            f'<td style="white-space:nowrap;color:#656d76">{created}</td>'
            f"</tr>"
        )
    owner_th = "<th>归口团队</th>" if show_owner_hint is not None else ""
    return (
        '<table border="1" cellpadding="7" cellspacing="0" '
        'style="border-collapse:collapse;border-color:#d0d7de;width:100%;font-size:13px;line-height:1.5">'
        '<tr style="background:#f6f8fa;color:#1f2328;text-align:left">'
        f"<th>#</th><th>归类</th><th>产品系列</th><th>工单标题（点击直达）</th>{owner_th}<th>创建时间</th>"
        "</tr>"
        + "".join(rows)
        + "</table>"
    )


def render_pm_email(
    repo: str,
    member_name: str,
    new_issues: list[dict],
    total_open_for_pm: int,
    pm_series_names: list[str],
    window_desc: str,
    is_init: bool,
) -> tuple[str, str]:
    today = datetime.now(BJT).strftime("%Y-%m-%d")
    bug_cnt = sum(1 for i in new_issues if "修Bug" in extract_issue_types(i))
    gap_cnt = sum(1 for i in new_issues if "补资料" in extract_issue_types(i))

    if is_init:
        subject = f"[文档工单] {member_name} 负责系列存量待处理总览（共 {len(new_issues)} 条）— {today}"
        headline = f"<b>{html_lib.escape(member_name)}</b> 您好，以下为您负责产品系列当前的 <b>{len(new_issues)}</b> 条存量待处理文档工单（含补资料 {gap_cnt} 条、涉及修Bug {bug_cnt} 条）："
    else:
        subject = f"[文档工单] {window_desc}新增待处理 {len(new_issues)} 条 — {today}"
        headline = (
            f"<b>{html_lib.escape(member_name)}</b> 您好，{html_lib.escape(window_desc)}您负责的产品系列共新增 "
            f"<b>{len(new_issues)}</b> 条文档工单（含补资料 {gap_cnt} 条、涉及修Bug {bug_cnt} 条）；"
            f"当前名下累计未关闭工单共 <b>{total_open_for_pm}</b> 条。"
        )

    filter_url = html_lib.escape(build_filter_url(repo, pm_series_names))
    table_html = render_issue_table(new_issues)
    body = f"""\
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:14px;color:#1f2328;max-width:960px">
<p>{headline}</p>
<p style="margin:14px 0">
  <a href="{filter_url}" style="display:inline-block;padding:8px 16px;background:#1f883d;color:#ffffff;text-decoration:none;border-radius:6px;font-weight:bold">
    一键查看我团队全部待处理工单（{total_open_for_pm} 条）
  </a>
</p>
{table_html}
<p style="margin-top:14px;padding:10px 12px;background:#f6f8fa;border-left:4px solid #0969da;color:#57606a;font-size:12px">
  <b>协作说明：</b>所有工单统一按产品系列归口对应产品经理团队。标记为 <b style="color:#d93f0b">修Bug</b> 的文档错误/矛盾项，请由产品经理核实后自行转发对应技术支持协同修正；上游规格书/手册修改并同步入库后再关闭工单。本邮件仅在工作日 10:00 发送，每人每日最多 1 封。
</p>
</body></html>"""
    return subject, body


def render_admin_email(
    repo: str,
    all_new: list[dict],
    unassigned_new: list[dict],
    owner_hint: dict[int, str],
    pm_notified_count: int,
    total_open: int,
    window_desc: str,
    is_init: bool,
) -> tuple[str, str]:
    today = datetime.now(BJT).strftime("%Y-%m-%d")
    if is_init:
        subject = f"[文档工单-管理员总览] 存量初始化汇总：共 {len(all_new)} 条（未归属 {len(unassigned_new)} 条）— {today}"
    else:
        subject = f"[文档工单-管理员总览] {window_desc}新增 {len(all_new)} 条（未归属 {len(unassigned_new)} 条）— {today}"

    unassigned_block = ""
    if unassigned_new:
        unassigned_block = (
            f'<h3 style="color:#d93f0b;margin-top:18px">⚠️ 未匹配到产品经理邮箱的兜底工单（{len(unassigned_new)} 条）</h3>'
            + render_issue_table(unassigned_new)
        )

    body = f"""\
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:14px;color:#1f2328;max-width:1020px">
<p><b>documents 仓库工单汇总（管理员总览）</b>：{html_lib.escape(window_desc)}共 <b>{len(all_new)}</b> 条，已分发通知 <b>{pm_notified_count}</b> 位产品经理；当前仓库累计 open 工单 <b>{total_open}</b> 条。</p>
{unassigned_block}
<h3 style="margin-top:18px">全部工单清单（{len(all_new)} 条）</h3>
{render_issue_table(all_new, show_owner_hint=owner_hint)}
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
    ap.add_argument("--mode", choices=("daily", "init-summary"), default="daily", help="daily=工作日增量汇总; init-summary=存量初始化总览")
    ap.add_argument("--since-hours", type=int, default=0, help="手动指定回溯小时数（0 表示自动：周一 72h / 周二~五 24h）")
    ap.add_argument("--dry-run", action="store_true", help="仅演练统计，不实际发送邮件")
    args = ap.parse_args()

    repo = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO).strip() or DEFAULT_REPO
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("[ERROR] GITHUB_TOKEN is required.", file=sys.stderr)
        return 1

    now_bjt = datetime.now(BJT)
    is_init = (args.mode == "init-summary")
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

    all_open = fetch_open_issues(repo, token)
    if is_init:
        target_issues = list(all_open)
        window_desc = "全部存量"
    else:
        target_issues = []
        for it in all_open:
            try:
                created_dt = datetime.fromisoformat(str(it["created_at"]).replace("Z", "+00:00"))
                if created_dt >= cutoff_utc:
                    target_issues.append(it)
            except Exception:
                continue

    print(f"[INFO] mode={args.mode} | open_total={len(all_open)} | target_issues={len(target_issues)} | lookback={lookback_hours}h")
    if not target_issues:
        print("[INFO] No issues in window; nothing to send.")
        return 0

    owners_raw = os.environ.get("ISSUE_OWNERS_JSON", "")
    notify_to_env = os.environ.get("NOTIFY_TO", "")
    members, series_to_members, admin_emails = parse_owners_config(owners_raw, notify_to_env)

    # 统计每位成员名下的原始系列名与全部 open 待办数
    member_series_names: dict[str, set[str]] = defaultdict(set)
    member_open_ids: dict[str, set[int]] = defaultdict(set)
    for it in all_open:
        for s in extract_issue_series(it):
            for mid in series_to_members.get(_norm_series_key(s), []):
                member_series_names[mid].add(s)
                member_open_ids[mid].add(it["number"])

    # 将本次目标工单按 PM 成员归组去重
    member_buckets: dict[str, list[dict]] = defaultdict(list)
    member_seen_nums: dict[str, set[int]] = defaultdict(set)
    owner_hint: dict[int, str] = {}
    unassigned: list[dict] = []

    for it in target_issues:
        num = it["number"]
        s_list = extract_issue_series(it)
        matched_mids: list[str] = []
        for s in s_list:
            for mid in series_to_members.get(_norm_series_key(s), []):
                if mid not in matched_mids:
                    matched_mids.append(mid)
        if not matched_mids:
            unassigned.append(it)
            owner_hint[num] = "未配置负责人"
        else:
            owner_hint[num] = "、".join(members[m]["name"] for m in matched_mids if m in members)
            for mid in matched_mids:
                if num not in member_seen_nums[mid]:
                    member_seen_nums[mid].add(num)
                    member_buckets[mid].append(it)

    print(f"[INFO] Matched PMs={len(member_buckets)}, unassigned={len(unassigned)}, admins={len(admin_emails)}")

    host = os.environ.get("SMTP_HOST", "").strip()
    port = int(os.environ.get("SMTP_PORT", "465").strip() or "465")
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()

    if args.dry_run:
        for mid, bucket in member_buckets.items():
            mname = members[mid]["name"]
            subj, _ = render_pm_email(
                repo, mname, bucket, len(member_open_ids[mid]),
                sorted(member_series_names[mid]), window_desc, is_init,
            )
            print(f"  [DRY-RUN PM] {mname}: {len(bucket)} issue(s) | total_open={len(member_open_ids[mid])} | subj={subj}")
        if admin_emails:
            subj_a, _ = render_admin_email(
                repo, target_issues, unassigned, owner_hint,
                len(member_buckets), len(all_open), window_desc, is_init,
            )
            print(f"  [DRY-RUN ADMIN] {len(admin_emails)} recipient(s) | subj={subj_a}")
        return 0

    if not (host and user and password):
        print("[WARN] SMTP credentials not configured; skipping email delivery cleanly.")
        return 0

    sent_pms = 0
    for mid, bucket in member_buckets.items():
        info = members.get(mid)
        if not info or not info.get("email"):
            continue
        subj, html_body = render_pm_email(
            repo, info["name"], bucket, len(member_open_ids[mid]),
            sorted(member_series_names[mid]), window_desc, is_init,
        )
        send_mail(host, port, user, password, [info["email"]], subj, html_body)
        sent_pms += 1

    if admin_emails:
        subj_a, html_a = render_admin_email(
            repo, target_issues, unassigned, owner_hint,
            sent_pms, len(all_open), window_desc, is_init,
        )
        send_mail(host, port, user, password, admin_emails, subj_a, html_a)

    print(f"[DONE] Sent digest emails: pm_emails={sent_pms}, admin_email={1 if admin_emails else 0}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
