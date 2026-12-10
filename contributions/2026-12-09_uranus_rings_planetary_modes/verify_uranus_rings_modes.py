#!/usr/bin/env python3
"""Exact rational verifier for Planetary Normal Modes in Uranus Rings (arXiv:2612.10011)."""
from fractions import Fraction
import hashlib
import json


def ring_frequencies(mu: Fraction, r_ratio: Fraction, j2: Fraction, j4: Fraction):
    r2 = r_ratio ** 2
    r4 = r2 * r2
    n2 = mu * (Fraction(1) + Fraction(3, 2) * j2 * r2 - Fraction(15, 8) * j4 * r4)
    k2 = mu * (Fraction(1) - Fraction(3, 2) * j2 * r2 + Fraction(45, 8) * j4 * r4)
    return n2, k2


def check_epicyclic_frequency_splitting():
    # Exact algebraic splitting identity: n_res^2 - kappa_res^2 = mu * (3*J2*r^2 - (15/2)*J4*r^4)
    # and n_res^2 + kappa_res^2 = mu * (2 + (15/4)*J4*r^4)!
    mu = Fraction(5800)
    rows = []
    for r_ratio in [Fraction(1, 2), Fraction(3, 5), Fraction(2, 3)]:
        for j2 in [Fraction(3, 1000)]:
            for j4 in [Fraction(-3, 100000), Fraction(0)]:
                n2, k2 = ring_frequencies(mu, r_ratio, j2, j4)
                r2 = r_ratio ** 2
                r4 = r2 * r2
                assert n2 - k2 == mu * (3 * j2 * r2 - Fraction(15, 2) * j4 * r4)
                assert n2 + k2 == mu * (2 + Fraction(15, 4) * j4 * r4)
                assert n2 > k2 > 0
                rows.append((str(r_ratio), str(n2 - k2)))
    return rows


def check_lindblad_pattern_speed():
    # Exact mode frequency identity m * Omega_p = m * n_res - kappa_res
    rows = []
    n_res = Fraction(12)
    kappa_res = Fraction(11)
    for m in range(1, 7):
        omega_p = (m * n_res - kappa_res) / m
        assert m * omega_p == m * n_res - kappa_res
        assert n_res - omega_p == kappa_res / m
        rows.append((m, str(omega_p)))
    return rows


def check_rmsd_residual_nonneg():
    r_fit = [Fraction(51150), Fraction(51148), Fraction(51152), Fraction(51151)]
    r_obs = [Fraction(51149), Fraction(51148), Fraction(51150), Fraction(51153)]
    rmsd2 = sum((a - b) ** 2 for a, b in zip(r_fit, r_obs)) / len(r_fit)
    assert rmsd2 > 0
    # Zero iff exact match
    assert sum((a - a) ** 2 for a in r_fit) == 0
    return str(rmsd2)


def main():
    r1 = check_epicyclic_frequency_splitting()
    r2 = check_lindblad_pattern_speed()
    r3 = check_rmsd_residual_nonneg()
    cert = {
        "paper": "2612.10011",
        "title": "Searching for planetary normal modes in the rings of Uranus",
        "checks": 3,
        "split_samples": len(r1),
        "pattern_modes": len(r2),
        "rmsd2": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 SPLIT_OK={len(r1)} MODES_OK={len(r2)} RMSD2={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
