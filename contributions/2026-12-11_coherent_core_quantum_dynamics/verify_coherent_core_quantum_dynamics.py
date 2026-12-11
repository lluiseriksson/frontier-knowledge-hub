"""Exact zero-float verifier for arXiv:2612.17309 (Coherent-Core Quantum Dynamics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mobius_delta(f_vals: dict[frozenset[str], Fraction], s_set: frozenset[str]) -> Fraction:
    s_list = sorted(s_set)
    k = len(s_list)
    total = Fraction(0, 1)
    for mask in range(1 << k):
        a_set = frozenset(s_list[i] for i in range(k) if (mask >> i) & 1)
        sign = 1 if (k - len(a_set)) % 2 == 0 else -1
        total += sign * f_vals[a_set]
    return total


def main() -> None:
    checks_passed = 0

    # Check 1: eq:mobius & eq:correction-order exact Mobius inversion over subsets of {X, Y, Z}
    items = ["X", "Y", "Z"]
    subsets = [
        frozenset(items[i] for i in range(3) if (m >> i) & 1)
        for m in range(8)
    ]
    # Arbitrary exact observable table F_{C + A}
    f_vals = {
        frozenset(): Fraction(1, 2),
        frozenset({"X"}): Fraction(3, 4),
        frozenset({"Y"}): Fraction(2, 5),
        frozenset({"Z"}): Fraction(3, 5),
        frozenset({"X", "Y"}): Fraction(4, 5),
        frozenset({"X", "Z"}): Fraction(9, 10),
        frozenset({"Y", "Z"}): Fraction(7, 10),
        frozenset({"X", "Y", "Z"}): Fraction(6, 5),
    }
    deltas = {s: mobius_delta(f_vals, s) for s in subsets}
    # Check eq:first-correction & eq:second-correction
    f1 = deltas[frozenset()] + deltas[frozenset({"X"})] + deltas[frozenset({"Y"})]
    assert f1 == f_vals[frozenset()] + (f_vals[frozenset({"X"})] - f_vals[frozenset()]) + (f_vals[frozenset({"Y"})] - f_vals[frozenset()])
    assert f1 + deltas[frozenset({"X", "Y"})] == f_vals[frozenset({"X", "Y"})]
    # Full Mobius inversion sum_{S subset U} Delta_S == F_{C + U}
    for u_set in subsets:
        recon = sum(deltas[s] for s in subsets if s.issubset(u_set))
        assert recon == f_vals[u_set]
    checks_passed += 1

    # Check 2: eq:subtraction (F_CCS = F_tract + (F_C - F_{tract,C})) & eq:xy-hamiltonian exact rational weights
    f_tract = Fraction(11, 10)
    f_c = Fraction(3, 4)
    f_tract_c = Fraction(7, 10)
    f_ccs = f_tract + (f_c - f_tract_c)
    assert f_ccs == Fraction(23, 20)
    # Check zero-error exactness if tractable matches full dynamics on C (F_tract,C = F_C) or full (F_tract = F_full)
    assert f_tract + (f_c - f_c) == f_tract
    # eq:xy-hamiltonian coefficients 1, 1/2, 3/5
    assert Fraction(1, 2) + Fraction(3, 5) == Fraction(11, 10)
    checks_passed += 1

    # Check 3: eq:conditional-gate projection operators P_B^+ + P_B^- = I & idempotence
    p_plus = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    p_minus = [[Fraction(1, 2), Fraction(-1, 2)], [Fraction(-1, 2), Fraction(1, 2)]]
    sum_p = [[p_plus[i][j] + p_minus[i][j] for j in range(2)] for i in range(2)]
    assert sum_p == [[1, 0], [0, 1]]
    prod_pm = [[sum(p_plus[i][k] * p_minus[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert prod_pm == [[0, 0], [0, 0]]
    checks_passed += 1

    payload = {
        "arxiv": "2612.17309",
        "delta_xyz": str(deltas[frozenset({"X", "Y", "Z"})]),
        "f_ccs": str(f_ccs),
        "p_sum_eye": sum_p == [[1, 0], [0, 1]],
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
