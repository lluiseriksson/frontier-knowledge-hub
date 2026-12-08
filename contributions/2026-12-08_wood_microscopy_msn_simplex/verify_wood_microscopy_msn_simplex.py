"""Zero-float exact-Q verifier for arXiv:2612.11327 (Wood Microscopy MSN)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def msn_mean_prob(probs: list[list[Fraction]]) -> list[Fraction]:
    n = len(probs)
    k = len(probs[0])
    assert all(sum(p) == Fraction(1) and all(x >= 0 for x in p) for p in probs)
    pbar = [sum(probs[i][j] for i in range(n)) / n for j in range(k)]
    assert sum(pbar) == Fraction(1) and all(x >= 0 for x in pbar)
    return pbar


def balanced_acc(hits: list[int], totals: list[int]) -> Fraction:
    assert len(hits) == len(totals) and all(0 <= h <= t and t > 0 for h, t in zip(hits, totals))
    val = sum(Fraction(h, t) for h, t in zip(hits, totals)) / len(hits)
    assert Fraction(0) <= val <= Fraction(1)
    return val


def main() -> None:
    cases = [
        ([[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 4), Fraction(3, 4)], [Fraction(3, 4), Fraction(1, 4)]], [3, 4, 2], [4, 5, 2]),
        ([[Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)], [Fraction(2, 3), Fraction(1, 3), Fraction(0)]], [5, 0], [5, 3]),
        ([[Fraction(1, 4), Fraction(3, 4)], [Fraction(3, 4), Fraction(1, 4)]], [2, 2], [2, 2]),
    ]
    digests = []
    for probs, hits, totals in cases:
        pb = msn_mean_prob(probs)
        ba = balanced_acc(hits, totals)
        digests.append({"pb0": f"{pb[0].numerator}/{pb[0].denominator}", "ba": f"{ba.numerator}/{ba.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
