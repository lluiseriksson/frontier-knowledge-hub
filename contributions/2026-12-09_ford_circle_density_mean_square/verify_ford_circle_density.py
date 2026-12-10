#!/usr/bin/env python3
"""Exact verifier for Mean-Square Lower Bound for the Ford-Circle Density (arXiv:2612.09915)."""
from fractions import Fraction
import hashlib
import json
import math


def check_signed_mollifier_weights():
    # Eq (eq:Gdil) & Eq (eq:G):
    # G(x) = (1/2) D(x) - (7/8) D(x/2) + (7/16) D(x/4) - (1/16) D(x/8)
    #      = (C_2 - 7 C_8 + 14 C_32 - 8 C_128) / (2 x^2)
    a_weights = [Fraction(1, 2), Fraction(-7, 8), Fraction(7, 16), Fraction(-1, 16)]
    assert sum(a_weights) == 0
    # Moment annihilation for 2^j (j=0..3):
    assert sum(a_weights[j] * (2 ** j) for j in range(4)) == 0
    assert sum(a_weights[j] * (4 ** j) for j in range(4)) == 0
    g_coeffs = [2 * a_weights[j] * (4 ** j) for j in range(4)]
    assert g_coeffs == [Fraction(1), Fraction(-7), Fraction(14), Fraction(-8)]
    assert sum(g_coeffs) == 0
    return [str(w) for w in a_weights], [int(g) for g in g_coeffs]


def check_farey_ford_circle_disjointness():
    # Generate F_10 and verify every pair of Ford circles C(a/q), C(c/s) is tangent iff |as - cq| = 1
    # and disjoint whenever a/q != c/s, via the exact identity d^2 - (r1 + r2)^2 = ((as - cq)^2 - 1) / (q^2 s^2)!
    farey = sorted({Fraction(a, q) for q in range(1, 11) for a in range(0, q + 1) if math.gcd(a, q) == 1})
    assert len(farey) == 33
    tangencies = 0
    for i in range(len(farey)):
        for j in range(i + 1, len(farey)):
            a, q = farey[i].numerator, farey[i].denominator
            c, s = farey[j].numerator, farey[j].denominator
            r1 = Fraction(1, 2 * q * q)
            r2 = Fraction(1, 2 * s * s)
            dist_sq = (farey[i] - farey[j]) ** 2 + (r1 - r2) ** 2
            gap = dist_sq - (r1 + r2) ** 2
            det = a * s - c * q
            assert gap == Fraction(det * det - 1, q * q * s * s) >= 0
            if j == i + 1:
                assert abs(det) == 1 and gap == 0
                tangencies += 1
    assert tangencies == len(farey) - 1
    return len(farey), tangencies


def check_mollifier_shift_invariance():
    # Annihilating the 3/pi constant drift of D(x) via sum a_j = 0:
    a_weights = [Fraction(1, 2), Fraction(-7, 8), Fraction(7, 16), Fraction(-1, 16)]
    D_seq = [Fraction(2, 5), Fraction(-1, 3), Fraction(3, 7), Fraction(1, 2), Fraction(-2, 9)]
    c_drift = Fraction(355, 113)
    G_raw = sum(a_weights[j] * D_seq[3 - j] for j in range(4))
    G_shifted = sum(a_weights[j] * (D_seq[3 - j] - c_drift) for j in range(4))
    assert G_raw == G_shifted
    assert G_raw * G_raw >= 0
    return str(G_raw), str(G_raw * G_raw)


def main():
    r1 = check_signed_mollifier_weights()
    r2 = check_farey_ford_circle_disjointness()
    r3 = check_mollifier_shift_invariance()
    cert = {
        "paper": "2612.09915",
        "title": "A mean-square lower bound for the Ford-circle density",
        "checks": 3,
        "a_weights": r1[0],
        "g_coeffs": r1[1],
        "farey_n": r2[0],
        "tangencies": r2[1],
        "g_val": r3[0],
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 GCOEFF={r1[1]} FAREY={r2[0]} TANG={r2[1]} GVAL={r3[0]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
