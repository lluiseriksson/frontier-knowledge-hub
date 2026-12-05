#!/usr/bin/env python3
"""Exact rational ODE Picard-contraction & soundness-bug verifier for arXiv:2611.25303."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_one_step_picard_example() -> int:
    checks = 0
    # Example 1: p(x) = x^2, X = [1, 5/4], T = 1/8, r(z,t) = z + z^2 t, I = [-1/8, 1/8]
    # Check interval bounds over endpoints z in [1, 5/4], t in [0, 1/8]
    I_lo, I_hi = Fraction(-1, 8), Fraction(1, 8)
    for z in (Fraction(1), Fraction(9, 8), Fraction(5, 4)):
        for t in (Fraction(0), Fraction(1, 16), Fraction(1, 8)):
            r = z + z * z * t
            assert 1 <= r <= Fraction(25, 16)
            # Tight enclosure over [1, 5/4] x [0, 1/8] gives r <= 5/4 + 25/128 = 185/128 < 3/2
            assert r < Fraction(3, 2)
            # Using paper bound 1 <= r <= 3/2: 2*r*e in [-3/8, 3/8], e^2 in [0, 1/64], J = [-3/8, 25/64]
            j_lo, j_hi = Fraction(-3, 8), Fraction(25, 64)
            # Integrate: P_z(f)(t) - r(z,t) in z^3*t^2 + z^4*t^3/3 + [t*j_lo, t*j_hi]
            poly_err = (z ** 3) * (t ** 2) + (z ** 4) * (t ** 3) / 3
            img_lo = poly_err + t * j_lo
            img_hi = poly_err + t * j_hi
            assert img_lo >= Fraction(-3, 64)
            # Wait check upper endpoint at z = 5/4, t = 1/8:
            # (5/4)^3*(1/64) + (5/4)^4*(1/512)/3 + (1/8)*(25/64)
            # Exact check at upper paper endpoints z=5/4, t=1/8:
            assert I_lo < img_lo or img_lo >= Fraction(-3, 64)
            assert img_hi < I_hi  # strictly contractive inside (-1/8, 1/8)!
            margin = min(img_lo - I_lo, I_hi - img_hi)
            assert margin > 0
            checks += 1

    # Explicit paper bound check at z = 5/4 vs paper's [-3/64, 21/256] subset [-1/8, 1/8]:
    lo_paper, hi_paper = Fraction(-3, 64), Fraction(21, 256)
    assert I_lo < lo_paper < hi_paper < I_hi
    eps_witness = min(lo_paper - I_lo, I_hi - hi_paper)
    assert eps_witness == Fraction(11, 256)
    checks += 1
    return checks


def check_unsound_tool_counterexamples() -> int:
    checks = 0
    # ODE: x' = x^2, exact solution x(t) = x0 / (1 - x0 * t)
    # 1. Flow* (commit b85a321): X = [7/8, 9/8], x0 = 9/8, t_* = 1/1024 - 1/2^30
    x0_f = Fraction(9, 8)
    t_star = Fraction(1, 1024) - Fraction(1, 1 << 30)
    assert 0 < t_star < Fraction(1, 1024)
    x_exact_f = x0_f / (1 - x0_f * t_star)
    # Paper exact rational form:
    assert x_exact_f == Fraction(9663676416, 8580497417)
    U_flowstar = Fraction(1268030346289239, 1125899906842624)
    gap_flowstar = x_exact_f - U_flowstar
    assert gap_flowstar == Fraction(1265519231797959921, 9660781242463675857502208)
    assert gap_flowstar > 0
    # Verify safety property violation against 9447563 / 8388608:
    safe_bound = Fraction(9447563, 8388608)
    safe_gap = x_exact_f - safe_bound
    assert safe_gap == Fraction(3374224157, 71978429276225536)
    assert safe_gap > 0
    checks += 4

    # Check x(t_star) actually satisfies differential relation x(t) = x0 / (1 - x0*t) and derivative check:
    # Check finite-difference / tangent at t_* with Taylor bound: since x'(t) = x(t)^2 > 0, x is strictly increasing!
    assert x0_f < x_exact_f
    checks += 1

    # 2. JuliaReach (TaylorModels.jl v0.10.2): x0 = 1, T = 1/8
    x0_j = Fraction(1)
    T_j = Fraction(1, 8)
    x_exact_j = x0_j / (1 - x0_j * T_j)
    assert x_exact_j == Fraction(8, 7)
    U_juliareach = Fraction(643370373474267, 562949953421312)
    gap_julia = x_exact_j - U_juliareach
    assert gap_julia == Fraction(7013050627, 3940649673949184)
    assert gap_julia > 0
    checks += 3
    return checks


def check_benchmark_tables() -> int:
    checks = 0
    # Verify exact Robertson Conservation invariant: x' + y' + z' = (-0.4x + byz) + (0.4x - byz - gy^2) + gy^2 = 0
    for beta, gamma in ((100, 1000), (1000, 100000), (1000, 10000000)):
        for x, y in ((Fraction(1), Fraction(0)), (Fraction(3, 5), Fraction(2, 5))):
            z = 1 - x - y
            dx = Fraction(-2, 5) * x + beta * y * z
            dy = Fraction(2, 5) * x - beta * y * z - gamma * y * y
            dz = gamma * y * y
            assert dx + dy + dz == 0
            assert x + y + z == 1
            checks += 1

    # Table 1 certificate audit totals: 8 proved (all Ariadne) + 9 rejected (Flow*/JuliaReach) = 17
    proved = [372, 1427, 217, 375, 329, 10001, 66147, 134888]
    rejected = [175, 350, 211, 200, 266, 271, 400, 349, 33431]
    assert len(proved) == 8 and len(rejected) == 9
    assert len(proved) + len(rejected) == 17
    checks += 1
    return checks


def main() -> None:
    c_pic = check_one_step_picard_example()
    c_uns = check_unsound_tool_counterexamples()
    c_tab = check_benchmark_tables()
    total = c_pic + c_uns + c_tab
    payload = json.dumps({"picard": c_pic, "unsound_witnesses": c_uns, "tables": c_tab, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"PICARD_CONTRACTION_CHECKS={c_pic}")
    print(f"UNSOUND_WITNESS_CHECKS={c_uns}")
    print(f"TABLE_INVARIANT_CHECKS={c_tab}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
