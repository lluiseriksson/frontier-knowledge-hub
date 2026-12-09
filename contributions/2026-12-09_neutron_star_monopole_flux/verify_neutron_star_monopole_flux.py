"""Exact-Q verifier for arXiv:2612.10460 (Neutron Star Magnetic Monopole Capture & Redshift)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_schwarzschild_capture_impact_param() -> dict:
    # From eq:bmax: b_max^2(w) = (r_eff^2 / (gamma^2 * w^2)) * (gamma^2 / (1 - 2*M/r_eff) - 1) > 0
    # where gamma^2 = 1 / (1 - w^2) for asymptotic speed w in (0, 1) and compactness 2*M/r_eff < 1
    r_eff = Fraction(12)
    M = Fraction(2)
    lapse_sq = 1 - Fraction(2 * M, r_eff)  # 1 - 4/12 = 2/3 > 0
    assert lapse_sq == Fraction(2, 3) > 0
    bmax_vals = []
    for w in [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
        gamma_sq = Fraction(1, 1 - w * w)
        b_sq = Fraction(r_eff * r_eff, gamma_sq * w * w) * (Fraction(gamma_sq, lapse_sq) - 1)
        # Note algebraic simplification: b_max^2(w) == r_eff^2 * ((1 - (1 - w^2)*lapse_sq) / (w^2 * lapse_sq))!
        b_sq_alt = (r_eff * r_eff) * Fraction(1 - (1 - w * w) * lapse_sq, w * w * lapse_sq)
        assert b_sq == b_sq_alt > 0
        bmax_vals.append(b_sq)
    return {"bmax_sq_w_half": str(bmax_vals[1])}


def check_tolman_chemical_potential_redshift() -> dict:
    # From eq:tk: (mu_inf / mu_s)^2 == 1 - 2*M/R in (0, 1) whenever R > 2*M (redshifted below surface value)
    M = Fraction(3, 2)
    for R in [Fraction(4), Fraction(6), Fraction(12)]:
        redshift_sq = 1 - Fraction(2 * M, R)
        assert Fraction(0) < redshift_sq < 1
    return {"checked_radii": 3}


def check_discrete_first_law_thermodynamics() -> dict:
    # From eq:firstlaw: eps_i/n_i - eps_{i-1}/n_{i-1} == (1/2)*(P_i/n_i^2 + P_{i-1}/n_{i-1}^2)*(n_i - n_{i-1})
    # Exact trapezoidal integration of d(eps/n) = P/n^2 dn for constant-adiabat proxy P(n) = k*n^2 => d(eps/n) = k dn
    k = Fraction(3, 4)
    n0, n1 = Fraction(2), Fraction(5)
    p0, p1 = k * n0 * n0, k * n1 * n1
    lhs = Fraction(k * n1, 1) - Fraction(k * n0, 1)
    rhs = Fraction(1, 2) * (Fraction(p1, n1 * n1) + Fraction(p0, n0 * n0)) * (n1 - n0)
    assert lhs == rhs == Fraction(9, 4)
    return {"trapezoidal_exact_step": str(lhs)}


def main() -> None:
    c1 = check_schwarzschild_capture_impact_param()
    c2 = check_tolman_chemical_potential_redshift()
    c3 = check_discrete_first_law_thermodynamics()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
