"""Exact zero-float verifier for arXiv:2612.09111 (ELECTRE TRI-Q Sorting)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def elec_profiles(g_sorted: list[Fraction], rhos: list[Fraction]) -> list[Fraction]:
    m = len(g_sorted)
    assert sum(rhos) == Fraction(1)
    k = len(rhos)
    profiles = []
    pi_h = Fraction(0)
    for h in range(k - 1):
        pi_h += rhos[h]
        s_h = math.ceil(pi_h * m)  # 1-indexed order statistic position in 1..m
        assert 1 <= s_h < m
        b_h = (g_sorted[s_h - 1] + g_sorted[s_h]) / Fraction(2)
        profiles.append(b_h)
    return profiles


def main() -> None:
    checks_passed = 0

    # Check 1: Ordering monotonicity b_1 <= b_2 <= b_3 & separability frequency check (prop:monotonicity, prop:separability)
    g_vals = [Fraction(2), Fraction(5), Fraction(7), Fraction(10), Fraction(13), Fraction(16), Fraction(21), Fraction(25), Fraction(29), Fraction(33)]
    # Geometric weights eq:georho with r = 1/2, k = 4, c = 2 (indices 1..4)
    r = Fraction(1, 2)
    raw = [r ** abs(h - 2) for h in range(1, 5)]  # [1/2, 1, 1/2, 1/4] -> sum = 9/4
    raw_sum = sum(raw)
    rhos = [w / raw_sum for w in raw]
    profs = elec_profiles(g_vals, rhos)
    for h in range(len(profs) - 1):
        assert profs[h] <= profs[h + 1]
    # Strict separability count match: #{a : g(a) <= b_h} == s_h
    pi_h = Fraction(0)
    for h, bh in enumerate(profs):
        pi_h += rhos[h]
        s_h = math.ceil(pi_h * len(g_vals))
        cnt_below = sum(1 for x in g_vals if x < bh)
        assert cnt_below == s_h
    checks_passed += 1

    # Check 2: Strictly increasing affine rescaling equivariance psi(x) = 3*x + 5 (prop:scale)
    def psi(x: Fraction) -> Fraction:
        return Fraction(3) * x + Fraction(5)

    g_scaled = [psi(x) for x in g_vals]
    profs_scaled = elec_profiles(g_scaled, rhos)
    for bh, bhs in zip(profs, profs_scaled):
        assert bhs == psi(bh)
    checks_passed += 1

    # Check 3: Category brackets kappa_j^-(a) >= kappa_j^+(a) with indifference threshold q_j >= 0 & agreement (eq:kappa, eq:agreement)
    q_indiff = Fraction(1)
    a_test = Fraction(11)
    kappa_minus = 1 + sum(1 for bh in profs if a_test >= bh - q_indiff)
    kappa_plus = 1 + sum(1 for bh in profs if a_test > bh + q_indiff)
    assert kappa_plus <= kappa_minus
    # Agreement index over 6 alternatives
    c1 = [1, 2, 2, 3, 4, 4]
    c2 = [1, 2, 3, 3, 4, 4]
    agreement = Fraction(sum(1 for u, v in zip(c1, c2) if u == v), len(c1))
    assert agreement == Fraction(5, 6)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09111",
        "checks": checks_passed,
        "profiles": [str(x) for x in profs],
        "kappa_minus": kappa_minus,
        "kappa_plus": kappa_plus,
        "agreement": str(agreement),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
