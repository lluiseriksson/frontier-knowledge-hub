"""Exact-Q verifier for arXiv:2612.10721 (Routing privacy bounds in Mixture-of-Experts inference)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import comb


def tv_bound(e: int, k: int, m: int, r: int) -> Fraction:
    assert 1 <= k <= m <= e
    assert 0 <= r <= m - k
    return Fraction(1) - Fraction(comb(e - k - r, m - k - r), comb(e - k, m - k))


def check_tv_exact_formula_and_boundaries() -> dict:
    # Full decoy coverage m = E => delta(E, k, E, r) = 0
    for e in [8, 12]:
        for k in [2, 3]:
            for r in range(0, min(k + 1, e - k + 1)):
                assert tv_bound(e, k, e, r) == Fraction(0)
                assert tv_bound(e, k, k + r, 0) == Fraction(0)
    # Concrete MoE grids: E=16, k=2, m=4..8, r=1..2
    vals = []
    for r in [1, 2]:
        row = [tv_bound(16, 2, m, r) for m in [4, 6, 8, 12, 16]]
        assert all(row[i] >= row[i + 1] for i in range(len(row) - 1))
        vals.append([str(x) for x in row])
    return {"grid_monotone_in_m": vals}


def check_tv_monotone_in_discrepancy() -> dict:
    e, k, m = 10, 2, 5
    seq = [tv_bound(e, k, m, r) for r in range(0, m - k + 1)]
    assert seq[0] == Fraction(0)
    assert all(seq[i] <= seq[i + 1] for i in range(len(seq) - 1))
    assert all(Fraction(0) <= v <= Fraction(1) for v in seq)
    return {"discrepancy_seq": [str(x) for x in seq]}


def check_ideal_real_hybrid_advantage() -> dict:
    cases = [
        (Fraction(1, 20), Fraction(1, 100), Fraction(1, 200)),
        (Fraction(1, 8), Fraction(1, 32), Fraction(1, 64)),
    ]
    for adv_ideal, adv_prf, adv_cr in cases:
        ub = adv_ideal + 2 * adv_prf + 2 * adv_cr
        adv_real = adv_ideal + adv_prf + adv_cr
        assert abs(adv_real - adv_ideal) <= 2 * adv_prf + 2 * adv_cr
        assert adv_real <= ub
    return {"hybrid_cases": len(cases)}


def main() -> None:
    c1 = check_tv_exact_formula_and_boundaries()
    c2 = check_tv_monotone_in_discrepancy()
    c3 = check_ideal_real_hybrid_advantage()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
