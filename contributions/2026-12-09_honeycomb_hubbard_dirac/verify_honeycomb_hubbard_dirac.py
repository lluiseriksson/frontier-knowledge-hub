"""Exact-Q verifier for arXiv:2612.11031 (honeycomb |f(k)|^2 = 3 + g(k) Dirac identity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_honeycomb_dispersion(c1: Fraction, s1: Fraction, c2: Fraction, s2: Fraction) -> dict[str, str]:
    assert c1 * c1 + s1 * s1 == 1 and c2 * c2 + s2 * s2 == 1
    f_sq = (1 + c1 + c2) ** 2 + (s1 + s2) ** 2
    cos_diff = c1 * c2 + s1 * s2
    g_k = 2 * c1 + 2 * c2 + 2 * cos_diff
    assert f_sq == 3 + g_k
    assert Fraction(-3, 1) <= g_k <= Fraction(6, 1)
    assert f_sq >= 0
    return {"f_sq": str(f_sq), "g_k": str(g_k)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)),      # Gamma point
        (Fraction(3, 5), Fraction(4, 5), Fraction(3, 5), Fraction(-4, 5)),     # symmetric Pythagorean
        (Fraction(-1, 2), Fraction(0, 1), Fraction(-1, 2), Fraction(0, 1)),    # sanity unit check below
    ]
    # Replace case 2 with exact unit-circle point (-1, 0) & (0, 1):
    cases[2] = (Fraction(-1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(1, 1))
    out = [check_honeycomb_dispersion(*c) for c in cases]
    assert out[0]["f_sq"] == "9" and out[0]["g_k"] == "6"
    assert out[2]["g_k"] == "-2" and out[2]["f_sq"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
