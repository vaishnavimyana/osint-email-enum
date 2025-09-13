# collectors/hunter_api.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()
HUNTER_API_KEY = os.getenv("HUNTER_API_KEY")

def hunter_domain_search(domain: str):
    """
    Call Hunter.io domain-search (returns JSON).
    Requires HUNTER_API_KEY set in .env
    """
    if not HUNTER_API_KEY:
        raise ValueError("Missing HUNTER_API_KEY in .env")

    url = f"https://api.hunter.io/v2/domain-search"
    params = {"domain": domain, "api_key": HUNTER_API_KEY}

    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

