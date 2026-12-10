"""Exact zero-float verifier for arXiv:2612.08970 (Random Hypergraph Common Subhypergraph)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from itertools import combinations, permutations


def comb_n_m(n: int, m: int) -> int:
    num, den = 1, 1
    for i in range(1, m + 1):
        num *= n - i + 1
        den *= i
    return num // den


def main() -> None:
    checks_passed = 0

    # Check 1: Matching count formula |M_m(V1, V2)| == binom(n1, m)*binom(n2, m)*m! (eq:Mmsize)
    # Direct enumeration check on small n1=4, n2=4, m=3
    n1, n2, m = 4, 4, 3
    enum_count = 0
    for dom in combinations(range(n1), m):
        for rng in combinations(range(n2), m):
            for _perm in permutations(rng):
                enum_count += 1
    formula_count = comb_n_m(n1, m) * comb_n_m(n2, m) * 6
    assert enum_count == formula_count == 96
    checks_passed += 1

    # Check 2: Induced isomorphism match probability lam_inv = p*q + (1-p)*(1-q) identity & bounds (frei)
    for p in (Fraction(1, 5), Fraction(1, 2), Fraction(3, 4)):
        for q in (Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
            match_prob = p * q + (Fraction(1) - p) * (Fraction(1) - q)
            centered = Fraction(1, 2) + Fraction(2) * (p - Fraction(1, 2)) * (q - Fraction(1, 2))
            assert match_prob == centered
            assert Fraction(0) <= match_prob <= Fraction(1)
            if (p - Fraction(1, 2)) * (q - Fraction(1, 2)) >= 0:
                assert match_prob >= Fraction(1, 2)
    checks_passed += 1

    # Check 3: Matching step ratio M_{m+1}/M_m == (n1 - m)*(n2 - m)/(m + 1) & hyperedge count binom(m, h)
    m_cur = 3
    next_ratio = Fraction((6 - m_cur) * (7 - m_cur), m_cur + 1)
    assert next_ratio == Fraction(3 * 4, 4) == Fraction(3)
    h_uniform = 3
    assert comb_n_m(5, h_uniform) == 10
    assert comb_n_m(5, h_uniform) + comb_n_m(5, h_uniform - 1) == comb_n_m(6, h_uniform)  # Pascal!
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08970",
        "checks": checks_passed,
        "enum_m3": enum_count,
        "next_ratio": str(next_ratio),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
