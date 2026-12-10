#!/usr/bin/env python3
"""Exact verifier for Geometric Inequalities for Statistical Submanifolds (arXiv:2612.09882)."""
from fractions import Fraction
import hashlib
import json


def check_chen_delta_coefficients():
    # Eqs (2.2.1) & (2.2.2):
    # a(n_1..n_k) = (1/2) * (n*(n-1) - sum n_j*(n_j-1))
    # b(n_1..n_k) = n^2 * (n + k - 1 - sum n_j) / (2 * (n + k - sum n_j))
    cases = [
        (5, [2]),
        (6, [2, 2]),
        (8, [3, 2]),
    ]
    res = []
    for n, parts in cases:
        k = len(parts)
        s = sum(parts)
        a_val = Fraction(n * (n - 1) - sum(nj * (nj - 1) for nj in parts), 2)
        b_val = Fraction(n * n * (n + k - 1 - s), 2 * (n + k - s))
        assert a_val >= 0 and b_val > 0
        res.append((str(a_val), str(b_val)))
    assert res[0] == ("9", "75/8")
    return res


def check_wintgen_scalar_curvature_gap():
    # Cor (C:2.2.1): rho <= H^2 + c, where rho = c + 2*(k1*k2 + k2*k3 + k3*k1)/(n*(n-1)), H = (k1+k2+k3)/n.
    # For n = 3: H^2 + c - rho == ((k1 - k2)^2 + (k2 - k3)^2 + (k3 - k1)^2) / 18 >= 0!
    c = Fraction(1, 2)
    triples = [
        (Fraction(1, 2), Fraction(-1, 3), Fraction(3, 4)),
        (Fraction(2, 5), Fraction(2, 5), Fraction(2, 5)),
        (Fraction(-1), Fraction(0), Fraction(2)),
    ]
    gaps = []
    for k1, k2, k3 in triples:
        H = (k1 + k2 + k3) / 3
        rho = c + (k1 * k2 + k2 * k3 + k3 * k1) / 3
        gap = H * H + c - rho
        exact_sos = ((k1 - k2) ** 2 + (k2 - k3) ** 2 + (k3 - k1) ** 2) / 18
        assert gap == exact_sos >= 0
        gaps.append(str(gap))
    assert gaps[1] == "0"  # totally umbilical case k1 == k2 == k3!
    return gaps


def check_ricci_shape_inequality():
    # Eq (2.2.6): Ric(e_1) <= n^2 H^2 / 4 + (n - 1) c.
    # For n = 3: n^2 H^2 / 4 + 2 c - (2 c + k1*(k2 + k3)) == (k1 - (k2 + k3))^2 / 4 >= 0!
    c = Fraction(1, 3)
    k1, k2, k3 = Fraction(5, 4), Fraction(1, 2), Fraction(-1, 3)
    H = (k1 + k2 + k3) / 3
    ric1 = 2 * c + k1 * (k2 + k3)
    rhs = Fraction(9, 4) * H * H + 2 * c
    assert rhs - ric1 == ((k1 - (k2 + k3)) ** 2) / 4 >= 0
    return str(rhs - ric1)


def main():
    r1 = check_chen_delta_coefficients()
    r2 = check_wintgen_scalar_curvature_gap()
    r3 = check_ricci_shape_inequality()
    cert = {
        "paper": "2612.09882",
        "title": "Geometric inequalities for statistical submanifolds: A survey",
        "checks": 3,
        "chen_ab": r1,
        "wintgen_gaps": r2,
        "ricci_gap": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 CHEN0={r1[0]} WINT={r2[0]} RIC={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
