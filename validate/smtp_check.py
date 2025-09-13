# validate/smtp_check.py
from validate_email_address import validate_email

def smtp_check(email: str) -> bool:
    """
    Checks if an email address exists by connecting to its SMTP server.
    Falls back to False if dependencies (pyDNS) are missing or check fails.
    """
    try:
        is_valid = validate_email(email, verify=True)
        return bool(is_valid)
    except Exception as e:
        print(f"⚠ SMTP check fallback for {email}: {e}")
        return False

