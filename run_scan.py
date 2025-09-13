# run_scan.py
from db.storage import init_db
from permute.permutator import generate_candidates
from validate.syntax_check import check_syntax, has_mx_record
from validate.smtp_check import smtp_check
from collectors.hunter_api import hunter_domain_search
from collectors.hibp_client import hibp_breaches
from analyzer.risk import compute_risk
import sqlite3
import sys


DB = "data/results.db"


def save_email(email, source, syntax_ok, mx_ok, smtp_ok, hunter_score,
               hibp_count, risk_score, risk_category, notes=""):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    try:
        cur.execute("""
        INSERT OR IGNORE INTO emails
        (email, source, syntax_ok, mx_ok, smtp_ok, hunter_score, hibp_count,
         risk_score, risk_category, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (email, source, int(syntax_ok), int(mx_ok), int(smtp_ok),
              hunter_score, hibp_count, risk_score, risk_category, notes))
        conn.commit()
    finally:
        conn.close()


def demo_run():
    """Run demo scan with fake names/domains."""
    print("Initializing DB...")
    init_db()
    cands = generate_candidates("Alice", "Smith", "example.com")
    for e in cands:
        syn = check_syntax(e)
        mx = has_mx_record(e.split('@')[-1])
        smtp_ok = smtp_check(e)
        hibp = hibp_breaches(e)
        risk_score, risk_category = compute_risk(syn, mx, hibp, sources=1)
        save_email(e, "permute", syn, mx, smtp_ok, None,
                   hibp, risk_score, risk_category, notes="demo data")
    print("✅ Demo run complete.")

def domain_run(domain):
    """Run a real scan for a given domain via Hunter.io."""
    print(f"🔎 Scanning real domain via Hunter.io: {domain}")
    init_db()

    results = hunter_domain_search(domain)
    emails = []
    if results and isinstance(results, dict):
        emails = results.get("data", {}).get("emails", [])

    if not emails:
        print(f"⚠ No emails found for {domain}")
        return 0   # return 0 if no emails

    inserted = 0
    for item in emails:
        email = item.get("value") if isinstance(item, dict) else None
        if not email:
            continue

        syn = check_syntax(email)
        mx = has_mx_record(email.split('@')[-1])
        try:
            smtp = smtp_check(email)
        except Exception as e:
            print(f"⚠ SMTP check fallback for {email}: {e}")
            smtp = False

        hunter_score = item.get("confidence", None) if isinstance(item, dict) else None
        hibp = hibp_breaches(email)
        risk_score, risk_category = compute_risk(syn, mx, hibp, sources=1)

        save_email(email, "hunter", syn, mx, smtp, hunter_score, hibp, risk_score, risk_category, notes=f"scanned {domain}")
        inserted += 1

    print(f"✅ Domain scan complete for {domain}. {inserted} emails saved to DB.")
    return inserted   # return number of inserted records




if __name__ == "__main__":
    if len(sys.argv) > 1:
        domain_run(sys.argv[1])
    else:
        demo_run()


