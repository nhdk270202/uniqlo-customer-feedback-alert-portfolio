from __future__ import annotations

import os
import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path


def send_email_with_attachment(
    subject: str,
    body: str,
    attachment_path: str | Path,
    sender: str | None = None,
    password: str | None = None,
    receiver: str | None = None,
    smtp_host: str = "smtp.gmail.com",
    smtp_port: int = 465,
) -> None:
    sender = sender or os.getenv("EMAIL_SENDER")
    password = password or os.getenv("EMAIL_APP_PASSWORD")
    receiver = receiver or os.getenv("EMAIL_RECEIVER")
    if not all([sender, password, receiver]):
        raise ValueError("Missing EMAIL_SENDER, EMAIL_APP_PASSWORD, or EMAIL_RECEIVER")

    attachment_path = Path(attachment_path)
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))

    with attachment_path.open("rb") as f:
        part = MIMEApplication(f.read(), Name=attachment_path.name)
    part["Content-Disposition"] = f'attachment; filename="{attachment_path.name}"'
    msg.attach(part)

    with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
