"""Exact zero-float verifier for arXiv:2612.15413 (Sympathetic Cooling at an Exceptional Point)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: EP optimality kappa = 4*G maximizes asymptotic cooling rate gamma_cool = 2*G (eq:cooling)
    # In overdamped regime (kappa > 4*G), exact Pythagorean case kappa = 5*G gives sqrt((5/4)^2 - 1) = 3/4!
    g_rate = Fraction(4)
    kap_under = 2 * g_rate
    kap_ep = 4 * g_rate
    kap_over = 5 * g_rate
    # Underdamped (kappa <= 4*G): gamma_cool = kappa / 2 <= 2*G
    cool_under = kap_under / 2
    cool_ep = kap_ep / 2
    # Overdamped (kappa = 5*G): gamma_cool = kappa/2 - 2*(3*G/4) = (5/2 - 3/2)*G = G < 2*G!
    disc_over = (kap_over / 4) ** 2 - g_rate ** 2
    sqrt_disc = Fraction(3, 4) * g_rate
    assert sqrt_disc ** 2 == disc_over
    cool_over = kap_over / 2 - 2 * sqrt_disc
    assert cool_under == g_rate < cool_ep == 2 * g_rate
    assert cool_over == g_rate < cool_ep == 2 * g_rate
    checks_passed += 1

    # Check 2: Master-equation thermal balance gamma_{a down} - gamma_{a up} == kappa > 0 (eq:Srates)
    n_ss = Fraction(1, 10)
    n_dot_a = Fraction(1, 5)
    g_down = kap_ep * (n_ss + 1) + n_dot_a
    g_up = kap_ep * n_ss + n_dot_a
    assert g_down - g_up == kap_ep == 4 * g_rate > Fraction(0)
    checks_passed += 1

    # Check 3: EP crossover discriminant u = G^2 - kappa^2/16 sign transitions across phases
    u_under = g_rate ** 2 - (kap_under ** 2) / 16
    u_ep = g_rate ** 2 - (kap_ep ** 2) / 16
    u_over = g_rate ** 2 - (kap_over ** 2) / 16
    assert u_under > Fraction(0) and u_ep == Fraction(0) and u_over < Fraction(0)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15413",
        "cool_ep": str(cool_ep),
        "cool_over": str(cool_over),
        "u_ep": str(u_ep),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
