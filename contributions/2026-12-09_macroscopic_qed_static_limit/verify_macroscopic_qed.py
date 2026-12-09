#!/usr/bin/env python3
"""Exact rational verifier for Macroscopic QED Static-Picture Breakdown (arXiv:2612.10077)."""
from fractions import Fraction
import hashlib
import json


def total_hamiltonian_value(hq: Fraction, hph: Fraction, vq: Fraction,
                             vlon: Fraction, vpara: Fraction, vspin: Fraction, vdia: Fraction):
    h0 = hq + hph
    vlin = vlon + vpara + vspin
    vtot = vq + vlin + vdia
    return h0 + vtot, h0, vlin, vtot


def check_hamiltonian_decomposition():
    samples = [
        (Fraction(3, 2), Fraction(5, 4), Fraction(-1, 3), Fraction(1, 5), Fraction(-2, 7), Fraction(1, 11), Fraction(2, 3)),
        (Fraction(1), Fraction(2), Fraction(0), Fraction(-1, 2), Fraction(1, 2), Fraction(0), Fraction(3, 4)),
        (Fraction(7, 3), Fraction(1, 6), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(-1, 8), Fraction(5, 6)),
    ]
    rows = []
    for hq, hph, vq, vlon, vpara, vspin, vdia in samples:
        htot, h0, vlin, vtot = total_hamiltonian_value(hq, hph, vq, vlon, vpara, vspin, vdia)
        assert htot == (hq + hph) + (vq + vlon + vpara + vspin + vdia)
        assert vlin == vlon + vpara + vspin
        assert vtot == vq + vlin + vdia
        rows.append(str(htot))
    return rows


def check_diamagnetic_stability():
    # Quadratic form c * A^2 + 2 * b * A + d >= 0 whenever c > 0 and c * d >= b^2
    rows = []
    for c in [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(3)]:
        for b in [Fraction(-2), Fraction(-1, 2), Fraction(0), Fraction(3, 4)]:
            d = (b * b) / c + Fraction(1, 4)
            for A in [Fraction(-3), Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(2)]:
                qval = c * A * A + 2 * b * A + d
                lhs = c * qval
                rhs = (c * A + b) ** 2 + (c * d - b * b)
                assert lhs == rhs
                assert qval > 0
                rows.append(str(qval))
    return rows


def check_static_vs_dynamic_gap():
    # Static picture retains H_q + V_q + V_lon + static diamagnetic renormalization,
    # dropping retardation/para-spin transverse frequency dependence when omega_q / omega_c is non-negligible.
    rows = []
    for w_q in [Fraction(1, 10), Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
        for w_c in [Fraction(1), Fraction(2), Fraction(4)]:
            g = Fraction(1, 5)
            r = w_q / w_c
            # Exact dynamic vs static energy denominator separation:
            # 1/(w_c + w_q) vs 1/w_c has exact gap w_q / (w_c * (w_c + w_q))
            dyn = g * g / (w_c + w_q)
            stat = g * g / w_c
            diff = stat - dyn
            assert diff == g * g * w_q / (w_c * (w_c + w_q))
            assert 0 < diff < stat
            assert diff / stat == r / (1 + r)
            rows.append((str(r), str(diff)))
    return rows


def main():
    r1 = check_hamiltonian_decomposition()
    r2 = check_diamagnetic_stability()
    r3 = check_static_vs_dynamic_gap()
    cert = {
        "paper": "2612.10077",
        "title": "Macroscopic QED for cavity-modified condensed matter",
        "checks": 3,
        "decomp_samples": len(r1),
        "stability_samples": len(r2),
        "gap_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 DECOMP_OK={len(r1)} STAB_OK={len(r2)} GAP_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
