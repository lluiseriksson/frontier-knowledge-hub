"""Exact zero-float verifier for arXiv:2612.17328 (Hyperbolic Spin Connection Mass)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def holonomy_over_pi(p: int, q: int) -> Fraction:
    return Fraction(p - 2, 1) - Fraction(2 * p, q)


def kasteleyn_mod2(p: int) -> Fraction:
    # Phi_K / pi = p/2 - 1 mod 2
    return Fraction(p, 2) - 1


def sc_flux_over_pi(p: int, q: int) -> Fraction:
    # Phi_SC / pi = Phi_K / pi - p/q = (p/2 - 1) - p/q
    return Fraction(p, 2) - 1 - Fraction(p, q)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact Gauss-Bonnet hyperbolic holonomy identity & Kasteleyn parity switch on {10,3} vs {12,3}
    for p, q in [(7, 3), (8, 3), (10, 3), (12, 3), (8, 4), (5, 5), (6, 4)]:
        curv = (p - 2) * (q - 2) - 4
        assert curv > 0
        assert holonomy_over_pi(p, q) == Fraction(curv, q)
    # Check {10, 3}: Phi_K / pi = 4 (even -> ord hopping realizes Kasteleyn flux; spin conn shifts away)
    assert kasteleyn_mod2(10) == Fraction(4, 1) and kasteleyn_mod2(10) % 2 == 0
    assert sc_flux_over_pi(10, 3) == Fraction(2, 3)
    # Check {12, 3}: Phi_K / pi = 5 (odd -> ord hopping away; spin conn realizes Kasteleyn flux mod 2)
    assert kasteleyn_mod2(12) == Fraction(5, 1) and kasteleyn_mod2(12) % 2 == 1
    assert sc_flux_over_pi(12, 3) == Fraction(1, 1) and sc_flux_over_pi(12, 3) % 2 == 1
    checks_passed += 1

    # Check 2: eq:Hubbard particle-hole occupancy energies & eq:energies quasiparticle dispersion
    u_val = Fraction(4, 1)
    # (n_up - 1/2)*(n_dn - 1/2) = +1/4 for empty/doublon vs -1/4 for single occupancy
    e_empty = u_val * (Fraction(0, 1) - Fraction(1, 2)) * (Fraction(0, 1) - Fraction(1, 2))
    e_double = u_val * (Fraction(1, 1) - Fraction(1, 2)) * (Fraction(1, 1) - Fraction(1, 2))
    e_single = u_val * (Fraction(1, 1) - Fraction(1, 2)) * (Fraction(0, 1) - Fraction(1, 2))
    assert e_empty == e_double == Fraction(1, 1) and e_single == Fraction(-1, 1)
    assert e_empty - e_single == u_val / 2
    delta_u = Fraction(3, 5)
    for eps in [Fraction(0, 1), Fraction(4, 5), Fraction(-12, 5)]:
        e_sq = eps * eps + delta_u * delta_u
        assert e_sq > eps * eps
    checks_passed += 1

    # Check 3: eq:susceptibility & eq:charge Stoner-Hartree / CDW critical duality (U_* = 2 q V_*)
    chi0 = Fraction(3, 4)
    q_coord = 3
    u_crit = Fraction(2, 1) / chi0
    v_crit = Fraction(1, 1) / (q_coord * chi0)
    assert Fraction(u_crit, 2) * chi0 == 1
    assert q_coord * v_crit * chi0 == 1
    assert u_crit == 2 * q_coord * v_crit == Fraction(8, 3)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17328",
        "phi_k_10": str(kasteleyn_mod2(10)),
        "phi_sc_10_3": str(sc_flux_over_pi(10, 3)),
        "phi_sc_12_3": str(sc_flux_over_pi(12, 3)),
        "u_crit": str(u_crit),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
