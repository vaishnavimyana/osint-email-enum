# collectors/hibp_client.py
import random
from utils.config import get
import requests

HIBP_API_KEY = get("HIBP_API_KEY")

def hibp_breaches(email: str):
    """
    Simulate breach counts if no API key is set.
    If HIBP_API_KEY is present, it will try the real API.
    """
    if not HIBP_API_KEY:
        # Demo mode: return fake breach count
        return random.randint(0, 3)

    url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
    headers = {
        "hibp-api-key": HIBP_API_KEY,
        "User-Agent": "OSINT-Email-Enum-Tool/1.0"
    }
    params = {"truncateResponse": "true"}
    try:
        r = requests.get(url, headers=headers, params=params, timeout=15)
        if r.status_code == 200:
            return len(r.json())
        elif r.status_code == 404:
            return 0
        else:
            r.raise_for_status()
    except Exception:
        # fallback to demo behavior
        return random.randint(0, 2)

if __name__ == "__main__":
    print("alice@example.com breaches:", hibp_breaches("alice@example.com"))
