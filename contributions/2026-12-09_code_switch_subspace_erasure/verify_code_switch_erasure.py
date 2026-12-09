#!/usr/bin/env python3
"""Exact rational verifier for Multilingual Code-Switch Subspace Erasure (arXiv:2612.10056)."""
from fractions import Fraction
import hashlib
import json


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def erase_direction(z, u):
    uu = dot(u, u)
    assert uu > 0
    coeff = dot(z, u) / uu
    return [zi - coeff * ui for zi, ui in zip(z, u)], coeff


def check_erasure_orthogonality_and_idempotence():
    zs = [
        [Fraction(3), Fraction(-1), Fraction(2), Fraction(5, 2)],
        [Fraction(-2), Fraction(4), Fraction(1, 3), Fraction(-3, 4)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
    ]
    us = [
        [Fraction(1), Fraction(2), Fraction(-1), Fraction(0)],
        [Fraction(2), Fraction(0), Fraction(3), Fraction(-1)],
    ]
    rows = []
    for z in zs:
        for u in us:
            z_del, coeff = erase_direction(z, u)
            assert dot(z_del, u) == 0
            # Idempotence: applying P_perp twice yields identical z_del
            z_del2, coeff2 = erase_direction(z_del, u)
            assert z_del2 == z_del and coeff2 == 0
            # Pythagorean conservation: ||z||^2 = ||z_del||^2 + coeff^2 * ||u||^2
            uu = dot(u, u)
            assert dot(z, z) == dot(z_del, z_del) + coeff * coeff * uu
            assert dot(z_del, z_del) <= dot(z, z)
            rows.append((str(coeff), str(dot(z_del, z_del))))
    return rows


def check_steering_injection_linearity():
    # z_inj(alpha) = z + alpha * u preserves orthogonal component & shifts u-projection linearly
    z = [Fraction(2), Fraction(-3), Fraction(1)]
    u = [Fraction(1), Fraction(2), Fraction(2)]  # ||u||^2 = 9
    uu = dot(u, u)
    base_proj = dot(z, u)
    rows = []
    for alpha in [Fraction(-2), Fraction(0), Fraction(1, 2), Fraction(3)]:
        z_inj = [zi + alpha * ui for zi, ui in zip(z, u)]
        assert dot(z_inj, u) == base_proj + alpha * uu
        # Deletion after injection equals deletion before injection!
        z_del_before, _ = erase_direction(z, u)
        z_del_after, _ = erase_direction(z_inj, u)
        assert z_del_before == z_del_after
        rows.append((str(alpha), str(dot(z_inj, u))))
    return rows


def check_logit_language_bias_odds():
    # Cleared odd-ratio log boundary: e^{b_t} = (P_E + eps) / (P_M + eps)
    # b_t > 0 <=> P_E > P_M; b_t = 0 <=> P_E = P_M; antisymmetry when swapping E <-> M
    eps = Fraction(1, 1000)
    rows = []
    for pe, pm in [(Fraction(7, 10), Fraction(2, 10)), (Fraction(3, 10), Fraction(3, 10)), (Fraction(1, 5), Fraction(4, 5))]:
        r_em = (pe + eps) / (pm + eps)
        r_me = (pm + eps) / (pe + eps)
        assert r_em * r_me == 1
        assert (r_em > 1) == (pe > pm)
        assert (r_em == 1) == (pe == pm)
        rows.append(str(r_em))
    return rows


def main():
    r1 = check_erasure_orthogonality_and_idempotence()
    r2 = check_steering_injection_linearity()
    r3 = check_logit_language_bias_odds()
    cert = {
        "paper": "2612.10056",
        "title": "Multilingual Language Models Encode Code-Switches",
        "checks": 3,
        "erasure_samples": len(r1),
        "steering_samples": len(r2),
        "odds_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 ERASURE_OK={len(r1)} STEER_OK={len(r2)} ODDS_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
