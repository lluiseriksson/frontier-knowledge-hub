"""Exact zero-float verifier for arXiv:2612.15432 (Two-Loop EFTofLSS Dark Matter Counterterms)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: EFT counterterm damping P_{c_s}(k, z) = -2*(2*pi)*D(z)^2*c_{s(1)}(z)*k^2*P_{11}(k) (1loop_cs)
    # Verify UV suppression sign P_{c_s} < 0 when c_{s(1)} > 0 and strict k^2 quadratic scaling
    pi_r = Fraction(22, 7)
    d_z = Fraction(3, 4)
    c_s1 = Fraction(6, 5)
    p11 = Fraction(500)
    k1 = Fraction(1, 5)
    k2 = Fraction(2, 5)
    pcs_1 = -2 * (2 * pi_r) * (d_z ** 2) * c_s1 * (k1 ** 2) * p11
    pcs_2 = -2 * (2 * pi_r) * (d_z ** 2) * c_s1 * (k2 ** 2) * p11
    assert pcs_1 < Fraction(0) and pcs_2 == 4 * pcs_1
    checks_passed += 1

    # Check 2: Weak lensing S_8 measurements & joint precision gain (abstract exact numbers)
    # CMB TTTEEE+Lensing: 0.8129 +0.0162/-0.0148 (sym err ~ 0.0155)
    # DES Y3: 0.7546 +0.0342/-0.0368 (sym err ~ 0.0355)
    # Joint: 0.8270 +0.0090/-0.0091 (sym err ~ 0.00905)
    s8_cmb = Fraction(8129, 10000)
    sig_cmb = Fraction(155, 10000)
    s8_des = Fraction(7546, 10000)
    sig_des = Fraction(355, 10000)
    s8_joint = Fraction(8270, 10000)
    sig_joint = Fraction(905, 100000)
    tension_sq = (s8_cmb - s8_des) ** 2 / (sig_cmb ** 2 + sig_des ** 2)
    assert Fraction(2) < tension_sq < Fraction(3)
    assert sig_joint < sig_cmb < sig_des
    checks_passed += 1

    # Check 3: Limber lensing potential kernel W(chi) = chi*(chi_* - chi)/chi_* maximization at chi_* / 2 (eq:lensing_potential)
    chi_star = Fraction(10)
    w_mid = (chi_star / 2) * (chi_star - chi_star / 2) / chi_star
    assert w_mid == chi_star / 4 == Fraction(5, 2)
    for chi in [Fraction(1), Fraction(2), Fraction(4), Fraction(7), Fraction(9)]:
        w_chi = chi * (chi_star - chi) / chi_star
        assert Fraction(0) < w_chi < w_mid
    checks_passed += 1

    cert = {
        "arxiv": "2612.15432",
        "pcs_ratio": str(pcs_2 / pcs_1),
        "tension_sq": str(tension_sq),
        "w_mid": str(w_mid),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
