"""Gmail SMTP sender. Credentials come from environment only (never hardcoded)."""
import os
import smtplib
from email.mime.text import MIMEText


def send_email(to_addr: str, subject: str, body: str) -> dict:
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()
    if not user or not password:
        raise RuntimeError("SMTP_USER / SMTP_PASSWORD not set (see .env.example)")

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_addr

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as server:
        server.login(user, password)
        server.sendmail(user, [to_addr], msg.as_string())

    return {"status": "sent", "from": user, "to": to_addr, "subject": subject}
