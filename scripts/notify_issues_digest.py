#!/usr/bin/env python3
"""每日新 issue 汇总邮件（GitHub Actions schedule 触发）。

拉取过去 24 小时新建的 issue，格式化后通过 SMTP 发一封汇总邮件；
没有新 issue 时静默退出，不发空信。

所需环境变量（GitHub Secrets）：
  GITHUB_TOKEN   Actions 自动注入（同仓库只读 issues 即可）
  SMTP_HOST      如 smtp.exmail.qq.com / smtp.163.com / smtp.qq.com
  SMTP_PORT      465（SSL）或 587（STARTTLS）
  SMTP_USER      发件邮箱地址
  SMTP_PASSWORD  邮箱授权码（不是登录密码）
  NOTIFY_TO      收件人，逗号分隔多个

用法（本地调试）：
  GITHUB_TOKEN=xxx SMTP_HOST=... SMTP_PORT=465 SMTP_USER=... \
  SMTP_PASSWORD=... NOTIFY_TO=a@b.com python scripts/notify_issues_digest.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import smtplib
import ssl
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

REPO = os.environ.get("GITHUB_REPOSITORY", "inhandnet/documents")
LOOKBACK_HOURS = int(os.environ.get("DIGEST_LOOKBACK_HOURS", "24"))


def fetch_new_issues(token: str) -> list[dict]:
    cutoff = (datetime.now(timezone.utc) - timedelta(hours=LOOKBACK_HOURS)).strftime("%Y-%m-%d")
    q = urllib.parse.urlencode(
        {"q": f"repo:{REPO} is:issue created:>={cutoff}",
         "sort": "created", "order": "desc", "per_page": 50}
    )
    url = f"https://api.github.com/search/issues?{q}"
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "issues-digest"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    return [i for i in data.get("items", []) if "pull_request" not in i]


def render_html(issues: list[dict]) -> str:
    rows = []
    for i in issues:
        created = i["created_at"][:16].replace("T", " ")
        user = i.get("user", {}).get("login", "-")
        body = (i.get("body") or "").strip().split("\n")[0][:80]
        rows.append(
            f"<tr><td>#{i['number']}</td>"
            f'<td><a href="{i["html_url"]}">{i["title"]}</a></td>'
            f"<td>{user}</td><td>{created}</td>"
            f"<td>{body}</td></tr>"
        )
    return f"""\
<html><body style="font-family:Arial,sans-serif;font-size:14px">
<p><b>documents 仓库每日新 issue 汇总</b>（{datetime.now(timezone.utc).strftime('%Y-%m-%d')}，
近 {LOOKBACK_HOURS} 小时新增 <b>{len(issues)}</b> 条）</p>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse">
<tr style="background:#f0f0f0"><th>#</th><th>标题</th><th>提交人</th><th>时间</th><th>摘要</th></tr>
{"".join(rows)}
</table>
<p style="color:#888">完整清单与审核说明见仓库内《销售agent反馈汇总.md》。</p>
</body></html>"""


def send_mail(host: str, port: int, user: str, password: str,
              to_addrs: list[str], subject: str, html: str) -> None:
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = ", ".join(to_addrs)
    msg.attach(MIMEText(html, "html", "utf-8"))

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
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="只打印不发信")
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN", "")
    host = os.environ.get("SMTP_HOST", "")
    port = int(os.environ.get("SMTP_PORT", "465"))
    user = os.environ.get("SMTP_USER", "")
    password = os.environ.get("SMTP_PASSWORD", "")
    to_addrs = [a.strip() for a in os.environ.get("NOTIFY_TO", "").split(",") if a.strip()]

    if not token:
        print("缺少 GITHUB_TOKEN"); return 1
    if not args.dry_run and not (host and user and password and to_addrs):
        print("缺少 SMTP_* / NOTIFY_TO 环境变量"); return 1

    issues = fetch_new_issues(token)
    print(f"近 {LOOKBACK_HOURS} 小时新 issue: {len(issues)} 条")
    if not issues:
        print("无新 issue，不发信"); return 0

    html = render_html(issues)
    subject = f"[documents] 每日新 issue 汇总：{len(issues)} 条"
    if args.dry_run:
        print(subject)
        print(html[:1500])
        return 0
    send_mail(host, port, user, password, to_addrs, subject, html)
    print(f"已发送给 {', '.join(to_addrs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
