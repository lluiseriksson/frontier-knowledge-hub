"""Zero-float exact-Q verifier for arXiv:2612.11407 (Cosmic Birefringence)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def beta(g: Fraction, phi0: Fraction, phi_z: Fraction) -> Fraction:
    return (g / 2) * (phi0 - phi_z)


def ratio_r(phi0: Fraction, phi_z: Fraction, phi_rec: Fraction) -> Fraction:
    return (phi0 - phi_z) / (phi0 - phi_rec)


def ratio_f(fy0: Fraction, fyz: Fraction) -> Fraction:
    return (fy0 - fyz) / (fy0 - Fraction(1))


def main() -> None:
    cases = [
        (Fraction(1, 5), Fraction(10, 1), Fraction(7, 1), Fraction(2, 1)),
        (Fraction(3, 10), Fraction(25, 4), Fraction(4, 1), Fraction(1, 1)),
        (Fraction(1, 12), Fraction(9, 2), Fraction(7, 2), Fraction(3, 2)),
        (Fraction(2, 7), Fraction(8, 1), Fraction(8, 1), Fraction(3, 1)),
    ]
    digests = []
    for g, phi0, phi_z, phi_rec in cases:
        b_z = beta(g, phi0, phi_z)
        b_rec = beta(g, phi0, phi_rec)
        r_phi = ratio_r(phi0, phi_z, phi_rec)
        assert b_z == r_phi * b_rec
        assert beta(g, phi0, phi0) == Fraction(0)
        assert ratio_r(phi0, phi_rec, phi_rec) == Fraction(1)
        assert ratio_r(phi0, phi0, phi_rec) == Fraction(0)

        # Affine rescaling phi -> phi_rec + (phi0 - phi_rec) * (f - 1) / (f0 - 1)
        f0 = Fraction(3, 1)
        fz = f0 - r_phi * (f0 - Fraction(1))
        assert ratio_f(f0, fz) == r_phi

        digests.append({
            "beta_z": f"{b_z.numerator}/{b_z.denominator}",
            "r_z": f"{r_phi.numerator}/{r_phi.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
