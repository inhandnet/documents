#!/usr/bin/env python3
"""Send a concise SMTP alert email when a critical GitHub Actions workflow fails or requires review.

Pure standard library (no pip install required).

Recipients resolution order:
  1. NOTIFY_TO env (comma-separated)
  2. ISSUE_OWNERS_JSON["admin_emails"] (reused from the existing workday digest config)
  3. NOTIFY_EMAILS env (comma-separated)

Never prints or leaks secrets; redacts common credential patterns in log excerpts.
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
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

BJT = timezone(timedelta(hours=8))

_SECRET_RE = re.compile(
    r"((?:Authorization[\s:=]+(?:Basic|Bearer)\s+|(?:Basic|Bearer)\s+|(?:Authorization|x-api-key|password|token|secret)[\s:=]+))([^\s\"',;}{]+)",
    re.IGNORECASE,
)


def redact(text: str) -> str:
    return _SECRET_RE.sub(r"\1***", text)


def resolve_recipients() -> list[str]:
    for key in ("NOTIFY_TO",):
        raw = os.environ.get(key, "").strip()
        if raw:
            addrs = [a.strip() for a in raw.split(",") if a.strip() and "@" in a]
            if addrs:
                return addrs

    owners_raw = os.environ.get("ISSUE_OWNERS_JSON", "").strip()
    if owners_raw:
        try:
            data = json.loads(owners_raw)
            raw_admins = data.get("admin_emails") or []
            if isinstance(raw_admins, str):
                raw_admins = [raw_admins]
            admins = [str(a).strip() for a in raw_admins if "@" in str(a)]
            if admins:
                return admins
        except Exception:
            pass

    raw = os.environ.get("NOTIFY_EMAILS", "").strip()
    if raw:
        addrs = [a.strip() for a in raw.split(",") if a.strip() and "@" in a]
        if addrs:
            return addrs

    return []


def collect_log_excerpt(log_paths: list[str], max_lines: int = 45, raw: bool = False) -> str:
    blocks: list[str] = []
    for p in log_paths:
        path = Path(p)
        if not path.is_file():
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        if not lines:
            continue
        if raw:
            excerpt = lines[:max_lines]
            blocks.append("\n".join(excerpt))
            continue
        # Prioritize error/guard/fail/review lines, fallback to tail
        key_lines = [
            ln for ln in lines
            if any(
                k in ln
                for k in (
                    "错误", "失败", "拦截", "待校验", "降级", "401", "403",
                    "ERROR", "FAIL", "REJECT", "REVIEW", "WARN", "Exception", "Traceback",
                )
            )
        ]
        excerpt = key_lines[-max_lines:] if key_lines else lines[-max_lines:]
        blocks.append(f"=== {path.name} ===\n" + "\n".join(excerpt))
    if not blocks:
        return "(未捕获到具体日志片段，请直接点击下方 Actions 运行链接查看完整日志)"
    return redact("\n\n".join(blocks))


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
    ap = argparse.ArgumentParser(description="Send SMTP alert/review email for GitHub Actions workflow.")
    ap.add_argument("--workflow", required=True, help="Human-readable workflow title")
    ap.add_argument("--summary", default="", help="Optional one-line status summary")
    ap.add_argument("--logs", nargs="*", default=[], help="Log file paths to excerpt")
    ap.add_argument("--level", choices=("error", "warn", "audit"), default="error", help="Alert level: error (default), warn (review), or audit (security notice)")
    ap.add_argument("--dry-run", action="store_true", help="Print rendered email summary without sending")
    args = ap.parse_args()

    repo = os.environ.get("GITHUB_REPOSITORY", "inhandnet/documents")
    server = os.environ.get("GITHUB_SERVER_URL", "https://github.com").rstrip("/")
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    run_num = os.environ.get("GITHUB_RUN_NUMBER", "")
    sha = os.environ.get("GITHUB_SHA", "")[:8]
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    actor = os.environ.get("GITHUB_ACTOR", "")
    run_url = f"{server}/{repo}/actions/runs/{run_id}" if run_id else f"{server}/{repo}/actions"
    now_str = datetime.now(BJT).strftime("%Y-%m-%d %H:%M BJT")

    to_addrs = resolve_recipients()
    excerpt = collect_log_excerpt(
        args.logs,
        max_lines=120 if args.level == "audit" else 45,
        raw=(args.level == "audit"),
    )

    if args.level == "warn":
        subject = f"[待校验] {args.workflow} 已放行但需人工抽查 (#{run_num or '?'} @ {sha or '?'})"
        heading = "GitHub Actions 内容安全待校验提醒（已放行）"
        heading_color = "#9a6700"
        summary_label = "抽查概况"
        log_label = "待校验日志摘录"
    elif args.level == "audit":
        subject = f"[安全提醒] {args.workflow} (#{run_num or '?'} @ {sha or '?'})"
        heading = "GitHub 仓库核心代码变动提醒"
        heading_color = "#bc4c00"
        summary_label = "变动概况"
        log_label = "提交与核心文件变动清单"
    else:
        subject = f"[告警] {args.workflow} 执行失败 (#{run_num or '?'} @ {sha or '?'})"
        heading = "GitHub Actions 执行失败告警"
        heading_color = "#cf222e"
        summary_label = "失败概况"
        log_label = "关键错误日志摘录"

    summary_html = f"<p><b>{summary_label}：</b>{html_lib.escape(args.summary)}</p>" if args.summary else ""
    html_body = f"""\
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:14px;color:#1f2328;max-width:860px">
<h3 style="color:{heading_color};margin:0 0 10px">{heading}</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;border-color:#d0d7de;font-size:13px;margin-bottom:12px">
  <tr><td style="background:#f6f8fa"><b>工作流</b></td><td>{html_lib.escape(args.workflow)}</td></tr>
  <tr><td style="background:#f6f8fa"><b>仓库 / 提交</b></td><td>{html_lib.escape(repo)} @ <code>{html_lib.escape(sha)}</code> ({html_lib.escape(event)} by {html_lib.escape(actor)})</td></tr>
  <tr><td style="background:#f6f8fa"><b>触发时间</b></td><td>{html_lib.escape(now_str)}</td></tr>
  <tr><td style="background:#f6f8fa"><b>运行详情</b></td><td><a href="{html_lib.escape(run_url)}">{html_lib.escape(run_url)}</a></td></tr>
</table>
{summary_html}
<p style="margin:10px 0 4px"><b>{log_label}：</b></p>
<pre style="background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:10px;font-size:12px;overflow-x:auto;white-space:pre-wrap">{html_lib.escape(excerpt)}</pre>
</body></html>"""

    if args.dry_run:
        print(f"[DRY-RUN] Level={args.level} | To={to_addrs} | Subject={subject}")
        print(excerpt[:500])
        return 0

    host = os.environ.get("SMTP_HOST", "").strip()
    port = int(os.environ.get("SMTP_PORT", "465").strip() or "465")
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()

    if not (host and user and password and to_addrs):
        print(
            f"[WARN] SMTP credentials or recipients missing (host={bool(host)}, user={bool(user)}, "
            f"pass={bool(password)}, recipients={len(to_addrs)}); skipping alert email."
        )
        return 0

    try:
        send_mail(host, port, user, password, to_addrs, subject, html_body)
        print(f"[OK] Sent {args.level} email to {len(to_addrs)} recipient(s): {subject}")
    except Exception as exc:
        # Never mask the original workflow status with an SMTP traceback
        print(f"[WARN] Failed to send {args.level} email: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
