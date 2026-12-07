from __future__ import annotations
from typing import Dict, List


def audit_markdown(md: str, keywords: List[str]) -> Dict[str, object]:
    has_h1 = any(line.startswith("# ") for line in md.splitlines())
    lower = md.lower()
    found = [k for k in keywords if k.lower() in lower]
    missing = [k for k in keywords if k.lower() not in lower]
    return {"has_h1": has_h1, "word_count": len(md.split()), "found_keywords": found, "missing_keywords": missing}
