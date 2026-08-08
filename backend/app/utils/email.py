"""
Console-based email utility (no SMTP required).
Prints email content to stdout for development.
For production, replace send_email() with an SMTP/SendGrid implementation.
"""

import logging
from app.core.config import settings

logger = logging.getLogger("chandas.email")


def send_email(to: str, subject: str, body: str) -> None:
    """Send an email. Currently prints to console; replace with SMTP for production."""
    if settings.EMAIL_BACKEND == "console":
        border = "=" * 60
        print(f"\n{border}")
        print(f"📧 EMAIL TO: {to}")
        print(f"   SUBJECT: {subject}")
        print(f"{border}")
        print(body)
        print(f"{border}\n")
        logger.info(f"[Email console] To={to}, Subject={subject}")
    # For SMTP production backend, add here:
    # elif settings.EMAIL_BACKEND == "smtp":
    #     send_smtp_email(to, subject, body)


def send_verification_email(email: str, username: str, token: str) -> None:
    subject = "Verify your Chandas account"
    verification_url = f"http://localhost:8080/pages/verify-email.html?token={token}"
    body = f"""
Hello {username},

Welcome to Chandas — the Sanskrit Prosody Analysis Platform!

Please verify your email address by clicking the link below:

{verification_url}

This link expires in 24 hours.

If you did not create this account, please ignore this email.

— The Chandas Team
"""
    send_email(email, subject, body)


def send_password_reset_email(email: str, username: str, token: str) -> None:
    subject = "Reset your Chandas password"
    reset_url = f"http://localhost:8080/pages/reset-password.html?token={token}"
    body = f"""
Hello {username},

You requested a password reset for your Chandas account.

Click the link below to reset your password:

{reset_url}

This link expires in 2 hours.

If you did not request this, please ignore this email.

— The Chandas Team
"""
    send_email(email, subject, body)
