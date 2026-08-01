import os
from email.message import EmailMessage

from aiosmtplib import SMTP


async def send_email_async(subject: str, recipient: str, body: str):
    message = EmailMessage()
    message["FROM"] = f"{os.getenv('MAIL_FROM')}"
    message["TO"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    smtp = SMTP(
        hostname=os.getenv("MAIL_HOST"),
        port=int(os.getenv("MAIL_PORT", "587")),
        start_tls=True,
    )

    await smtp.connect()
    await smtp.login(os.getenv("MAIL_USERNAME"), os.getenv("MAIL_PASSWORD"))  # type: ignore
    await smtp.send_message(message)
    await smtp.quit()
