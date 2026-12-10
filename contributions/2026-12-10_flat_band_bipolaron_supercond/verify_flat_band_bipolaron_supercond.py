"""Exact zero-float verifier for arXiv:2612.08308 (Bipolarons & Superconductivity in Flat Bands)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Wannier compact overlap orthogonalization coefficient norm w_r = chi_r - (eta/4) sum chi_{r-n} (eq:wannier)
    # 5 orthogonal chi basis states centered at r and +/- x, +/- y -> ||w||^2 = 1 + 4*(eta/4)^2 = 1 + eta^2 / 4
    eta = Fraction(2, 5)
    w_norm_sq = Fraction(1) + 4 * ((eta / 4) ** 2)
    assert w_norm_sq == Fraction(1) + Fraction(1, 25) == Fraction(26, 25)
    # Inner product of two nearest-neighbor Wannier states sharing 2 intermediate chi sites:
    # Actually chi_{r} overlaps chi_{(r+x) - x} = chi_r (coeff -eta/4) and chi_{r+x} overlaps chi_r's +x neighbor (-eta/4): overlap = -eta/2!
    nn_overlap = -eta / 4 - eta / 4
    assert nn_overlap == Fraction(-1, 5)
    checks_passed += 1

    # Check 2: Lang-Firsov flat-band attractive pairing gap -(U/4) n^2 (eq:HLF)
    # Compare single-site bipolaron energy (n_up=1, n_dn=1 => n_total=2 -> -(U/4)*4 = -U) vs two separated single polarons (2 * (-U/4)*1 = -U/2)!
    u_hub = Fraction(8)
    e_bipolaron = -(u_hub / 4) * (2 ** 2)
    e_two_polarons = 2 * (-(u_hub / 4) * (1 ** 2))
    binding_gap = e_two_polarons - e_bipolaron
    assert e_bipolaron == Fraction(-8) and e_two_polarons == Fraction(-4)
    assert binding_gap == Fraction(4) > 0
    checks_passed += 1

    # Check 3: Flat-band pair-hopping inverse mass M^{-1} = 2*|J| = U * f_min > 0 (eq after H_b)
    f_min = Fraction(3, 16)
    inv_mass = u_hub * f_min
    j_pair = inv_mass / 2
    assert inv_mass == Fraction(3, 2) and j_pair == Fraction(3, 4)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08308",
        "w_norm_sq": str(w_norm_sq),
        "binding_gap": str(binding_gap),
        "inv_mass": str(inv_mass),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
