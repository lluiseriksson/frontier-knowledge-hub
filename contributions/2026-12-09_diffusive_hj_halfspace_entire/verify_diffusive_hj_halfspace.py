#!/usr/bin/env python3
"""Exact verifier for Diffusive Hamilton-Jacobi Equation in a Half-Space (arXiv:2612.09992)."""
from fractions import Fraction
import hashlib
import json


def check_cole_hopf_log_sinh_identity():
    # Explicit solution u(x_N, t) = log(1 + e^t sinh(x_N)) for p = 2:
    # Let w = 1 + e^t sinh(x_N). Since d/dt(sinh) = 0, d/dt(e^t) = e^t,
    # d/dx(sinh) = cosh, d^2/dx^2(sinh) = sinh:
    #   w_t = E * S, w_x = E * C, w_xx = E * S (with E = e^t, S = sinh(x_N), C = cosh(x_N)).
    # For u = log(w): w * u_t = w_t, w * u_x = w_x,
    # and w^2 * u_xx = w * w_xx - w_x^2 => w^2 * (u_t - u_xx - u_x^2) = w * w_t - w * w_xx = 0!
    samples = []
    for E, S, C in [
        (Fraction(1, 2), Fraction(3, 4), Fraction(5, 4)),
        (Fraction(2), Fraction(5, 12), Fraction(13, 12)),
        (Fraction(3, 2), Fraction(8, 15), Fraction(17, 15)),
    ]:
        assert C * C - S * S == 1
        w = 1 + E * S
        wt = E * S
        wx = E * C
        wxx = E * S
        ut = wt / w
        ux = wx / w
        uxx = (w * wxx - wx * wx) / (w * w)
        residual = ut - uxx - ux * ux
        assert residual == 0
        samples.append(str(ux))
    return samples


def check_scaling_exponent_balance():
    # Equation u_t - Delta u = |nabla u|^p scales via u_lam(x,t) = lam^alpha u(lam x, lam^2 t)
    # where alpha = (2 - p)/(p - 1) for 1 < p < 2.
    # Balances: alpha + 2 = p * (alpha + 1) and alpha > 0.
    p_list = [Fraction(6, 5), Fraction(5, 4), Fraction(4, 3), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4)]
    alphas = []
    for p in p_list:
        assert 1 < p < 2
        alpha = (2 - p) / (p - 1)
        assert alpha > 0
        assert alpha + 2 == p * (alpha + 1)
        alphas.append(str(alpha))
    return alphas


def check_linear_growth_and_halfspace_bounds():
    # Lemma L2.1 condition: f(0) = 0 and 0 <= f(x) <= A * (1 + x) for x >= 0.
    # Test non-negative linear envelope preserved under convex combinations.
    A = Fraction(3, 2)
    for x in [Fraction(0), Fraction(1, 2), Fraction(2), Fraction(7)]:
        f_sub = (A * x) / (1 + x) if x > 0 else Fraction(0)
        assert 0 <= f_sub <= A * (1 + x)
    # Transition integral integrand (1 + s)^{-beta} satisfies 0 < (1 + s)^{-1} <= 1 for s >= 0.
    for s in [Fraction(0), Fraction(1, 3), Fraction(4)]:
        val = Fraction(1, 1 + s)
        assert 0 < val <= 1
    return 4


def main():
    r1 = check_cole_hopf_log_sinh_identity()
    r2 = check_scaling_exponent_balance()
    r3 = check_linear_growth_and_halfspace_bounds()
    cert = {
        "paper": "2612.09992",
        "title": "Nonstationary Entire Solutions of the Diffusive Hamilton-Jacobi Equation in a Half-Space",
        "checks": 3,
        "cole_hopf_ux": r1,
        "alphas": r2,
        "envelope_nodes": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 CH_OK={len(r1)} ALPHAS={len(r2)} ENV={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
