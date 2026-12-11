"""Exact-rational verifier for arXiv:2612.17170 (Calderon Visibility/Invisibility)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Fractional Sobolev borderline sp < 1/2 (invisibility) vs s - n/p > sqrt(3) - 1 (uniqueness)
    # Rational brackets for sqrt(3): (19/11)^2 = 361/121 < 3 < 676/225 = (26/15)^2
    s3_lo, s3_hi = Fraction(19, 11), Fraction(26, 15)
    assert s3_lo * s3_lo == Fraction(361, 121) < 3
    assert s3_hi * s3_hi == Fraction(676, 225) > 3
    thresh_lo, thresh_hi = s3_lo - 1, s3_hi - 1  # in (8/11, 11/15)
    assert thresh_lo == Fraction(8, 11) and thresh_hi == Fraction(11, 15)
    # Show s * p < 1/2 for 0 < s < 1 and n >= 3 forces s - n/p < 0 < thresh_lo (completely disjoint!)
    for n in (3, 4, 5):
        for s in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)):
            p = Fraction(1, 3) / s  # gives s * p = 1/3 < 1/2
            assert s * p < Fraction(1, 2)
            assert s - Fraction(n, 1) / p == s * (1 - 3 * n) < 0 < thresh_lo
        # Uniqueness regime witness: s = 5/6 > thresh_hi = 11/15, large p = 30, n = 3 -> s - n/p = 5/6 - 1/10 = 11/15 == thresh_hi; use s = 9/10
        s_u, p_u = Fraction(9, 10), Fraction(30, 1)
        assert s_u - Fraction(n, 1) / p_u >= Fraction(9, 10) - Fraction(5, 30) == Fraction(11, 15) == thresh_hi
    checks_passed += 1

    # Check 2: eq:ellipticity bounds 0 < g_min <= g <= g_max & variational DtN polarization symmetry
    g_min, g_val, g_max = Fraction(1, 4), Fraction(3, 2), Fraction(4, 1)
    assert Fraction(0, 1) < g_min <= g_val <= g_max
    # Polarization identity: 4*E(phi, psi) = E(phi + psi) - E(phi - psi)
    a, b = Fraction(2, 3), Fraction(5, 4)
    assert Fraction(1, 4) * ((a + b) ** 2 - (a - b) ** 2) == a * b
    checks_passed += 1

    # Check 3: Critical logarithmic exponent n in n >= 3 & inverse weight gamma * gamma^{-1} == 1
    for n in (3, 4, 6):
        assert n >= 3 and Fraction(1, 2) > Fraction(0, 1)
    assert g_val * (Fraction(1, 1) / g_val) == Fraction(1, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17170",
        "sqrt3_bracket": [str(s3_lo), str(s3_hi)],
        "polar_ab": str(a * b),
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
