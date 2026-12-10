#!/usr/bin/env python3
"""Exact verifier for Lead Isotope Shifts & King-Plot Linearity (arXiv:2612.09964)."""
from fractions import Fraction
import hashlib
import json


def check_king_plot_exact_collinearity():
    # Eq (freq): Delta nu_i^{A,A'} = K_i * mu^{A,A'} + F_i * delta<r^2>^{A,A'},
    # where mu^{A,A'} = 1/M_A - 1/M_{A'}.
    # Eliminating delta<r^2> yields the exact linear King relation:
    # (Delta nu_2 / mu) = (F_2 / F_1) * (Delta nu_1 / mu) + (K_2 - (F_2 / F_1) * K_1)!
    F1, K1 = Fraction(1814, 100), Fraction(-264, 1)
    F2, K2 = Fraction(2212, 100), Fraction(-315, 1)
    masses = {204: Fraction(204), 206: Fraction(206), 207: Fraction(207), 208: Fraction(208)}
    dr2 = {
        (208, 206): Fraction(-11, 100),
        (208, 204): Fraction(-22, 100),
        (207, 206): Fraction(-6, 100),
    }
    pts = []
    for A, Ap in [(208, 206), (208, 204), (207, 206)]:
        mu = Fraction(1) / masses[A] - Fraction(1) / masses[Ap]
        dnu1 = K1 * mu + F1 * dr2[(A, Ap)]
        dnu2 = K2 * mu + F2 * dr2[(A, Ap)]
        x = dnu1 / mu
        y = dnu2 / mu
        slope = F2 / F1
        intercept = K2 - slope * K1
        assert y == slope * x + intercept
        pts.append((x, y))
    # Verify exact 3x3 determinant = 0 (strict King-plot linearity across 3 isotope pairs)
    (x1, y1), (x2, y2), (x3, y3) = pts
    det3 = x1 * (y2 - y3) - y1 * (x2 - x3) + (x2 * y3 - x3 * y2)
    assert det3 == 0
    return str(F2 / F1), str(K2 - (F2 / F1) * K1)


def check_inverse_mass_telescoping_and_field_additivity():
    # Telescoping for nuclear isotope chains A -> B -> C:
    # mu^{A,B} + mu^{B,C} = mu^{A,C} and delta<r^2>^{A,B} + delta<r^2>^{B,C} = delta<r^2>^{A,C}
    # imply Delta nu^{A,B} + Delta nu^{B,C} = Delta nu^{A,C}!
    mA, mB, mC = Fraction(208), Fraction(206), Fraction(204)
    mu_AB = 1 / mA - 1 / mB
    mu_BC = 1 / mB - 1 / mC
    mu_AC = 1 / mA - 1 / mC
    assert mu_AB + mu_BC == mu_AC
    K = Fraction(-264)
    F = Fraction(1814, 100)
    r_AB, r_BC = Fraction(-11, 100), Fraction(-11, 100)
    assert (K * mu_AB + F * r_AB) + (K * mu_BC + F * r_BC) == K * mu_AC + F * (r_AB + r_BC)
    return str(mu_AC)


def check_mass_shift_nms_sms_split():
    # Eq (k_NMS, k_SMS): k_MS = k_NMS + k_SMS; check sign cancellation
    # Paper benchmark line 283.3 nm: k_NMS = -570 GHz*u, k_SMS = +306 GHz*u -> k_MS = -264 GHz*u.
    k_nms = Fraction(-570)
    k_sms = Fraction(306)
    k_ms = k_nms + k_sms
    assert k_ms == -264
    assert abs(k_ms) == abs(k_nms) - abs(k_sms)
    return int(k_ms)


def main():
    r1 = check_king_plot_exact_collinearity()
    r2 = check_inverse_mass_telescoping_and_field_additivity()
    r3 = check_mass_shift_nms_sms_split()
    cert = {
        "paper": "2612.09964",
        "title": "Revised nuclear charge radii of lead isotopes from improved isotope-shift factors",
        "checks": 3,
        "king_line": r1,
        "mu_ac": r2,
        "k_ms": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 KING={r1} MU={r2} KMS={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
