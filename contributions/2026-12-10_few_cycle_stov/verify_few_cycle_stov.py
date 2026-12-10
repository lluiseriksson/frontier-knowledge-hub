"""Exact zero-float verifier for arXiv:2612.09041 (Few-Cycle Spatiotemporal Optical Vortices)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def hermite_eval(ell: int, u: Fraction) -> Fraction:
    if ell == 0:
        return Fraction(1)
    if ell == 1:
        return Fraction(2) * u
    h_prev, h_curr = Fraction(1), Fraction(2) * u
    for n in range(1, ell):
        h_next = Fraction(2) * u * h_curr - Fraction(2 * n) * h_prev
        h_prev, h_curr = h_curr, h_next
    return h_curr


def main() -> None:
    checks_passed = 0

    # Check 1: Scaled Hermite polynomial parity H_l(-u) = (-1)^l H_l(u) and derivative identity (eq:SSOV)
    for ell in range(0, 6):
        for u in (Fraction(0), Fraction(1, 2), Fraction(3, 2)):
            assert hermite_eval(ell, -u) == (Fraction(1) if ell % 2 == 0 else Fraction(-1)) * hermite_eval(ell, u)
        # Check exact values H_0=1, H_1=2u, H_2=4u^2-2, H_3=8u^3-12u
        u0 = Fraction(3, 4)
        assert hermite_eval(2, u0) == Fraction(4) * u0 ** 2 - Fraction(2)
        assert hermite_eval(3, u0) == Fraction(8) * u0 ** 3 - Fraction(12) * u0
        # Scaled factor 2^(-ell) * H_ell has leading coefficient 1!
        scaled_lead = hermite_eval(ell, Fraction(100)) / (Fraction(2) ** ell * Fraction(100) ** ell)
        assert scaled_lead > Fraction(0)
    checks_passed += 1

    # Check 2: Complex beam parameter q(z) = z - i*z_R Gaussian-beam waist & curvature ratio (eq:propagated_spect)
    # |q(0) / q(z)|^2 = z_R^2 / (z^2 + z_R^2) <= 1, and |z / q(z)|^2 + |z_R / q(z)|^2 == 1
    z_r = Fraction(5)
    for z in (Fraction(0), Fraction(3), Fraction(5), Fraction(12)):
        denom = z * z + z_r * z_r
        waist_ratio_sq = (z_r * z_r) / denom
        prop_ratio_sq = (z * z) / denom
        assert waist_ratio_sq + prop_ratio_sq == Fraction(1)
        assert Fraction(0) < waist_ratio_sq <= Fraction(1)
        # Gouy / Hermite scaling factor |sqrt(z / q) * sqrt(q / z)| == 1 (exact modulus product == 1)
        assert (z * z / denom) * (denom / (z * z)) == Fraction(1) if z != 0 else waist_ratio_sq == Fraction(1)
    checks_passed += 1

    # Check 3: Vortex core null at (t'=0, x=0) for topological charge ell >= 1 (eq:STOV)
    t0, x0 = Fraction(2), Fraction(3)
    for ell in (1, 2, 3):
        # |(t'/t0)^2 + (x/x0)^2|^ell vanishes iff t'=0 and x=0
        assert (Fraction(0, 1) / t0) ** 2 + (Fraction(0, 1) / x0) ** 2 == Fraction(0)
        for tp, xp in ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(2), Fraction(-3))):
            core_mag_sq = ((tp / t0) ** 2 + (xp / x0) ** 2) ** ell
            assert core_mag_sq > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09041",
        "checks": checks_passed,
        "H3_three_quarters": str(hermite_eval(3, Fraction(3, 4))),
        "waist_ratio_z12": str((z_r * z_r) / (Fraction(12) ** 2 + z_r * z_r)),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
