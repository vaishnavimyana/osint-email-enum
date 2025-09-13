# validate/syntax_check.py
import re
import dns.resolver

EMAIL_REGEX = re.compile(r"^[^@]+@[^@]+\.[^@]+$")

def check_syntax(email: str) -> bool:
    """Quick regex check for valid email format"""
    return EMAIL_REGEX.match(email) is not None

def has_mx_record(domain: str) -> bool:
    """Check if a domain has MX records"""
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return len(answers) > 0
    except Exception as e:
        print(f"⚠ MX lookup failed for {domain}: {e}")
        return False

