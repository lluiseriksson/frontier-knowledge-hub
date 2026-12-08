"""Exact-Q verifier for Runnalls Gaussian Mixture merge mean & variance excess (arXiv:2612.11279)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def merge_pair(w1: Fraction, m1: Fraction, p1: Fraction, w2: Fraction, m2: Fraction, p2: Fraction):
    w = w1 + w2
    b1 = w1 / w
    b2 = w2 / w
    m_merge = b1 * m1 + b2 * m2
    excess = b1 * b2 * (m1 - m2) ** 2
    p_merge = b1 * p1 + b2 * p2 + excess
    rhs_second_moment = b1 * (p1 + m1 ** 2) + b2 * (p2 + m2 ** 2)
    return {
        "w": str(w),
        "m_merge": str(m_merge),
        "p_merge": str(p_merge),
        "excess": str(excess),
        "second_moment_match": (p_merge + m_merge ** 2 == rhs_second_moment),
        "excess_nonneg": (excess >= 0),
    }


def main() -> None:
    cases = [
        (Fraction(1, 3), Fraction(2, 1), Fraction(3, 4), Fraction(2, 3), Fraction(-1, 1), Fraction(5, 4)),
        (Fraction(3, 8), Fraction(5, 2), Fraction(7, 5), Fraction(5, 8), Fraction(1, 2), Fraction(9, 10)),
        (Fraction(1, 4), Fraction(4, 3), Fraction(1, 2), Fraction(3, 4), Fraction(4, 3), Fraction(3, 2)),
    ]
    out = [merge_pair(*c) for c in cases]
    assert all(x["second_moment_match"] and x["excess_nonneg"] for x in out)
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
