# permute/permutator.py
from typing import List

COMMON_PATTERNS = [
    "{first}.{last}",
    "{first}{last}",
    "{f}{last}",
    "{first}{l}",
    "{first}_{last}",
    "{last}.{first}",
]

def generate_candidates(first: str, last: str, domain: str) -> List[str]:
    f = (first or "").lower().strip()
    l = (last or "").lower().strip()
    mid = {"first": f, "last": l, "f": f[0] if f else "", "l": l[0] if l else ""}
    out = []
    for p in COMMON_PATTERNS:
        local = p.format(**mid)
        out.append(f"{local}@{domain}")
    # dedupe
    seen = set(); uniq=[]
    for e in out:
        if e not in seen:
            seen.add(e); uniq.append(e)
    return uniq

if __name__ == "__main__":
    print(generate_candidates("Alice", "Smith", "example.com"))
