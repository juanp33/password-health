#!/usr/bin/env python3
"""Assess a password locally using transparent, educational heuristics."""

from __future__ import annotations

import getpass
import math
import re

COMMON_WORDS = ("password", "admin", "qwerty", "welcome", "letmein", "123456")


def assess(password: str) -> dict[str, object]:
    """Return feedback only; the password itself is never included in the result."""
    warnings: list[str] = []
    lower = password.lower()
    if len(password) < 14:
        warnings.append("Use at least 14 characters.")
    if any(word in lower for word in COMMON_WORDS):
        warnings.append("Avoid common words and default credentials.")
    if re.search(r"(.)\1\1", password):
        warnings.append("Avoid repeated characters.")
    if re.search(r"(?:012|123|234|abc|bcd|qwe|wer)", lower):
        warnings.append("Avoid predictable sequences.")

    pools = sum((any(c.islower() for c in password), any(c.isupper() for c in password),
                 any(c.isdigit() for c in password), any(not c.isalnum() for c in password)))
    alphabet = (26 if any(c.islower() for c in password) else 0) + (26 if any(c.isupper() for c in password) else 0) + (10 if any(c.isdigit() for c in password) else 0) + (32 if any(not c.isalnum() for c in password) else 0)
    bits = round(len(password) * math.log2(alphabet), 1) if alphabet else 0
    rating = "strong" if len(password) >= 14 and pools >= 3 and not warnings else "needs improvement"
    return {"rating": rating, "estimated_bits": bits, "character_pools": pools, "warnings": warnings}


def main() -> None:
    password = getpass.getpass("Password to assess (not stored): ")
    result = assess(password)
    print(f"Rating: {result['rating']}")
    print(f"Estimated search-space: {result['estimated_bits']} bits")
    print(f"Character pools used: {result['character_pools']}/4")
    for warning in result["warnings"]:
        print(f"- {warning}")


if __name__ == "__main__":
    main()
