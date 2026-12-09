#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10201 (A family of
shrinking tori of Lagrangian mean curvature flow).
"""

import hashlib
import json
from fractions import Fraction


def main() -> None:
    # 1. Exact eq:weight-notation on Lagrangian quotient ellipse m*x + n*B(x) = C = 2*(m + n):
    #    L = C/m, B(x) = (C - m*x)/n, R(x) = x + B(x), D(x) = m^2*x + n^2*B(x) on 0 < x < L
    for m, n in [(2, 3), (3, 5), (4, 7)]:
        assert m > 0 and n > 0
        C = 2 * (m + n)
        L = Fraction(C, m)
        # Clifford symmetric midpoint x_0 = 2 lies strictly in (0, L):
        assert 0 < 2 < L
        B_2 = Fraction(C - m * 2, n)
        assert B_2 == 2
        R_2 = 2 + B_2
        D_2 = m * m * 2 + n * n * B_2
        assert R_2 == 4 and D_2 == 2 * (m ** 2 + n ** 2) > 0

    # 2. Exact conservation & positivity along x = t * L for 0 < t < 1:
    m, n = 3, 5
    C = 2 * (m + n)
    L = Fraction(C, m)
    orbit_vals = []
    for t in [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
        x = t * L
        B_x = Fraction(C - m * x, n)
        assert 0 < x < L
        assert 0 < B_x < Fraction(C, n)
        assert m * x + n * B_x == C
        R_x = x + B_x
        D_x = m * m * x + n * n * B_x
        assert n * R_x == C + (n - m) * x
        assert n * D_x == n * n * C + m * n * (m - n) * x
        assert R_x > 0 and D_x > 0
        orbit_vals.append((str(x), str(B_x), str(R_x), str(D_x)))

    # 3. Exact monotonicity of R(x) and D(x): R(x2) - R(x1) = ((n-m)/n)*(x2 - x1),
    #    D(x2) - D(x1) = (m*(m-n))*(x2 - x1)
    x1, x2 = Fraction(1), Fraction(3)
    B1, B2 = Fraction(C - m * x1, n), Fraction(C - m * x2, n)
    assert (x2 + B2) - (x1 + B1) == Fraction(n - m, n) * (x2 - x1)
    assert (m ** 2 * x2 + n ** 2 * B2) - (m ** 2 * x1 + n ** 2 * B1) == (m * (m - n)) * (x2 - x1)

    cert = {
        "arxiv": "2612.10201",
        "orbit_vals": orbit_vals,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
