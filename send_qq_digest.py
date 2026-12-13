#!/usr/bin/env python3
"""Send a UTF-8 Markdown digest through QQ Mail SMTP."""

import argparse
import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("markdown_file", type=Path)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--sender", default=os.environ.get("QQ_MAIL_ADDRESS"))
    parser.add_argument("--recipient", default=os.environ.get("QQ_MAIL_ADDRESS"))
    args = parser.parse_args()
    if not args.sender or not args.recipient:
        raise SystemExit("缺少发件人或收件人，请设置 QQ_MAIL_ADDRESS 或提供 --sender/--recipient。")

    auth_code = os.environ.get("QQ_SMTP_AUTH_CODE")
    if not auth_code:
        raise SystemExit("缺少环境变量 QQ_SMTP_AUTH_CODE，请配置 QQ 邮箱 SMTP 授权码。")

    body = args.markdown_file.read_text(encoding="utf-8")
    message = EmailMessage()
    message["Subject"] = args.subject
    message["From"] = args.sender
    message["To"] = args.recipient
    message.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.qq.com", 465, context=context, timeout=30) as smtp:
        smtp.login(args.sender, auth_code)
        smtp.send_message(message)


if __name__ == "__main__":
    main()
