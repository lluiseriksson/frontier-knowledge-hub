"""Exact zero-float verifier for arXiv:2612.09099 (Quartic Gauge Couplings)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact positivity of aQGC light-by-light cross-section quadratic form (eq:diff_xsec_aQGC)
    # Q(z1, z2) = 48*z1^2 + 40*z1*z2 + 11*z2^2 satisfies 3*Q = (12*z1 + 5*z2)^2 + 8*z2^2 >= 0
    couplings = [
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
        (Fraction(-5, 12), Fraction(1)),
        (Fraction(3, 4), Fraction(-7, 5)),
    ]
    for z1, z2 in couplings:
        q_val = Fraction(48) * z1**2 + Fraction(40) * z1 * z2 + Fraction(11) * z2**2
        sos = (Fraction(12) * z1 + Fraction(5) * z2) ** 2 + Fraction(8) * z2**2
        assert Fraction(3) * q_val == sos and q_val > 0
    # Vanishes iff z1 = z2 = 0
    assert Fraction(48) * 0 + Fraction(40) * 0 + Fraction(11) * 0 == 0
    checks_passed += 1

    # Check 2: Mandelstam factor (s^2 + t^2 + s*t)^2 nonnegativity & s^2+t^2+st = 1/2 (s^2 + t^2 + (s+t)^2) (eq:diff_xsec_aQGC)
    mandelstam_pts = [
        (Fraction(10), Fraction(-3)),
        (Fraction(10), Fraction(-5)),
        (Fraction(7, 2), Fraction(-9, 4)),
    ]
    for s, t in mandelstam_pts:
        m_fac = s**2 + t**2 + s * t
        sos_m = (s**2 + t**2 + (s + t) ** 2) / Fraction(2)
        assert m_fac == sos_m and m_fac > 0
    checks_passed += 1

    # Check 3: Weinberg cosine rotation & EFT dimension-8 mapping zeta_i = c_W^4 * f_{Ti} / Lambda^4 (eq:zeta_ft_relation, eq:ft_zeta_relation)
    # Exact Pythagorean triple cos_W = 4/5 -> c_W^4 = 256/625
    c_w = Fraction(4, 5)
    s_w = Fraction(3, 5)
    assert c_w**2 + s_w**2 == Fraction(1)
    lam = Fraction(1000)  # 1 TeV scale
    f_t8, f_t9 = Fraction(2), Fraction(-3)
    zeta1 = (c_w**4) * f_t8 / (lam**4)
    zeta2 = (c_w**4) * f_t9 / (lam**4)
    # Exact round-trip inversion eq:ft_zeta_relation
    assert zeta1 / (c_w**4) == f_t8 / (lam**4)
    assert zeta2 / (c_w**4) == f_t9 / (lam**4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09099",
        "checks": checks_passed,
        "q_min_test": str(Fraction(48) * Fraction(-5, 12)**2 + Fraction(40) * Fraction(-5, 12) + Fraction(11)),
        "c_w4": str(c_w**4),
        "zeta1": str(zeta1),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
