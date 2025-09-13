# analyzer/risk.py

def compute_risk(syntax_ok: bool, mx_ok: bool, hibp_count: int, smtp_ok: bool = None, sources: int = 1):
    """
    Compute a numeric risk score (0–100) and a category.
    Factors:
      - syntax_ok: must pass for email to be valid
      - mx_ok: must pass for domain to accept mail
      - smtp_ok: checks mailbox deliverability
      - hibp_count: how many breaches found
      - sources: how many sources confirmed the email (hunter, permutations, leaks, etc.)
    """
    score = 0

    # Syntax check
    if syntax_ok:
        score += 20
    else:
        return (0, "Invalid")  # invalid format → not usable

    # MX check
    if mx_ok:
        score += 20
    else:
        score -= 10  # risky domain

    # SMTP check
    if smtp_ok is True:
        score += 25
    elif smtp_ok is False:
        score -= 15  # mailbox rejected

    # HIBP breach count
    if hibp_count == 0:
        score += 15
    elif hibp_count < 3:
        score += 5
    else:
        score -= 10

    # Multiple sources confirming existence
    score += min(sources * 5, 15)

    # Normalize
    if score < 0:
        score = 0
    elif score > 100:
        score = 100

    # Category
    if score >= 70:
        category = "Low Risk"
    elif score >= 40:
        category = "Medium Risk"
    else:
        category = "High Risk"

    return (score, category)

