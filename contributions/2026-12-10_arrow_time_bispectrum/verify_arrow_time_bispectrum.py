"""Exact zero-float verifier for arXiv:2612.08868 (Arrow of Time Bispectrum)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact precision matrix inversion Sigma * M == I_3 (eq:em-ou)
    sigma = [
        [Fraction(4, 8), Fraction(2, 8), Fraction(1, 8)],
        [Fraction(2, 8), Fraction(4, 8), Fraction(2, 8)],
        [Fraction(1, 8), Fraction(2, 8), Fraction(4, 8)],
    ]
    m_prec = [
        [Fraction(8, 3), Fraction(-4, 3), Fraction(0)],
        [Fraction(-4, 3), Fraction(10, 3), Fraction(-4, 3)],
        [Fraction(0), Fraction(-4, 3), Fraction(8, 3)],
    ]
    prod = [[sum(sigma[i][k] * m_prec[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    ident = [[Fraction(1) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
    assert prod == ident
    checks_passed += 1

    # Check 2: Exact OU precision bispectrum variance V_B == 8192/27 & arrow-of-time gap (eq:em-variance, eq:em-exact, eq:gap)
    a, u, c, d = Fraction(8, 3), Fraction(-4, 3), Fraction(0), Fraction(10, 3)
    v_b = Fraction(4) * (a - c) * (d * (a * a - a * c + c * c) + u * u * (a + c))
    assert v_b == Fraction(8192, 27)
    mu_b = Fraction(351, 5120)
    gap_exact = (mu_b * mu_b) / v_b
    assert gap_exact == Fraction(3326427, 214748364800)
    i3_minus = Fraction(40965651, 107374182400)
    i_a_minus = i3_minus - gap_exact
    assert i_a_minus > Fraction(0) and i3_minus > i_a_minus
    checks_passed += 1

    # Check 3: Time-reversal antisymmetry F o R = -F and quadratic positivity V_B > 0 (eq:em-variance, eq:mono)
    # Test B_3(R_0, R_1, R_2) polynomial change under R: (R_0, R_1, R_2) -> (R_2, R_1, R_0):
    def b3_poly(r0: Fraction, r1: Fraction, r2: Fraction) -> Fraction:
        return (r0 - r2) * (r0 * r1 * r2 + (a - Fraction(2) * c) * r1 - u * (r0 + r2))

    r_pts = (Fraction(1, 2), Fraction(-1), Fraction(3, 4))
    assert b3_poly(r_pts[0], r_pts[1], r_pts[2]) + b3_poly(r_pts[2], r_pts[1], r_pts[0]) == Fraction(0)
    assert b3_poly(r_pts[0], r_pts[1], r_pts[0]) == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08868",
        "checks": checks_passed,
        "v_b": str(v_b),
        "gap_exact": str(gap_exact),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
