#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06483 (Identifying codes in generalized quadrangles)."""

from fractions import Fraction
import hashlib
import json
import math


def main() -> None:
    # 1. Verify Prop prop:GeneralLowerBoundIdCodes on twin-free C_6 with identifying code C = {0, 1, 2, 4} (size c = 4, deg k = 2):
    n = 6
    k_deg = 2
    closed_nbhd = {v: {(v - 1) % n, v, (v + 1) % n} for v in range(n)}
    # Verify twin-free
    assert len({frozenset(closed_nbhd[v]) for v in range(n)}) == n

    C = {0, 1, 2, 4}
    c = len(C)
    sigs = {v: frozenset(closed_nbhd[v] & C) for v in range(n)}
    assert all(len(s) >= 1 for s in sigs.values())
    assert len(set(sigs.values())) == n

    # Check a_i <= binom(c, i) and GeneralLowerBoundIdCodes for EVERY m = 1..6
    a_counts = {i: sum(1 for v in range(n) if len(sigs[v]) == i) for i in range(c + 2)}
    for i in range(1, c + 1):
        assert a_counts[i] <= math.comb(c, i)
    for m in range(1, 7):
        lhs = m * n - sum((m - i) * math.comb(c, i) for i in range(1, m))
        rhs = c * (k_deg + 1)
        assert lhs <= rhs

    # 2. Check exact specialization m = 3 recovers Gravier bound (Prop prop:GravierLowerBoundIdCode):
    # (3 * V - 2*c - c*(c-1)/2 <= c*(k + 1)) <=> 6*V <= c^2 + (2k + 5)*c
    for v_test in (10, 15, 25):
        for c_test in (4, 6, 8):
            for k_test in range(c_test + 1, c_test + 8):
                lhs3 = Fraction(3 * v_test - 2 * c_test - math.comb(c_test, 2), 1)
                rhs3 = Fraction(c_test * (k_test + 1), 1)
                gravier = Fraction(v_test, 1) <= Fraction(c_test ** 2, 6) + Fraction((2 * k_test + 5) * c_test, 6)
                assert (lhs3 <= rhs3) == gravier

    # 3. Check GQ(2, 2) symplectic generalized quadrangle W(2) (15 points, k = 6 collinear neighbors, twin-free)
    # Parameter check: |V| = (s+1)(st+1) = 3*5 = 15, degree k = s(t+1) = 6, check minimum feasible c under m = 3:
    # 90 <= c^2 + 17c => c = 5 gives 25 + 85 = 110 >= 90, while c = 4 gives 16 + 68 = 84 < 90!
    assert 4 ** 2 + (2 * 6 + 5) * 4 < 6 * 15 <= 5 ** 2 + (2 * 6 + 5) * 5

    witness = {
        "arxiv_id": "2612.06483",
        "c6_id_code_size": c,
        "c6_m1_to_m6_ok": True,
        "m3_gravier_equiv_ok": True,
        "gq22_gravier_c_lb": 5,
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
