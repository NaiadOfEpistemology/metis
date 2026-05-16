import smtplib
import os
import secrets
from email.message import EmailMessage
from dotenv import load_dotenv
load_dotenv()
EMAIL=os.getenv("EMAIL")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")
def send_verification_email(to_email: str, code: str):
    msg = EmailMessage()
    msg["Subject"] = "Metis - Verification Code"
    msg["From"] = EMAIL
    msg["To"] = to_email
    msg.set_content(f"""
Welcome to Metis.

Your verification code is:

{code}

This code expires in 15 minutes.
""")
    smtp=smtplib.SMTP("smtp.gmail.com",587,timeout=10)
    smtp.starttls()
    smtp.login(EMAIL,EMAIL_PASSWORD)
    smtp.send_message(msg)
    smtp.quit()