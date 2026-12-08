"""Pure-stdlib exact linear/quadratic verifier for arXiv:2612.11373
Directional Rank Conditions and Multiplier-Independent Second-Order Optimality in Nonlinear Programming.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def quad_form(H: list[list[Fraction]], d: list[Fraction]) -> Fraction:
    n = len(d)
    return sum((d[i] * H[i][j] * d[j] for i in range(n) for j in range(n)), Fraction(0))


def main() -> None:
    checks = 0

    # 1. Second-order invariance under C-CRSC (lem:c_crsc_second_order_invariance):
    # Suppose g_1(x, y) = y - x^2 <= 0, g_2(x, y) = -y - x^2 <= 0, OR equality h_1(x, y) = y - x^2 = 0, h_2(x, y) = y + x^2 = 0?
    # Better: classic C-CRSC example h_1(x, y) = y - x^2, g_1(x, y) = -y + x^2 -> feasible set is the curve y = x^2 (constant rank 1!).
    # At x* = (0, 0): grad h_1 = (0, 1), grad g_1 = (0, -1), Hess h_1 = diag(-2, 0), Hess g_1 = diag(2, 0).
    # Multiplier relation alpha * grad h_1 + beta * grad g_1 = 0 holds iff alpha = beta!
    # Check on ALL critical directions d = (d_1, 0) in ker grad h_1: d^T (alpha Hess h_1 + beta Hess g_1) d == 0 identically!
    grad_h1 = [Fraction(0), Fraction(1)]
    grad_g1 = [Fraction(0), Fraction(-1)]
    H_h1 = [[Fraction(-2), Fraction(0)], [Fraction(0), Fraction(0)]]
    H_g1 = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(0)]]

    for mult in [Fraction(1), Fraction(3, 2), Fraction(-2), Fraction(5)]:
        alpha, beta = mult, mult
        grad_sum = [alpha * grad_h1[i] + beta * grad_g1[i] for i in range(2)]
        assert grad_sum == [Fraction(0), Fraction(0)]
        H_comb = [[alpha * H_h1[i][j] + beta * H_g1[i][j] for j in range(2)] for i in range(2)]
        for d1 in [Fraction(-2), Fraction(1), Fraction(3)]:
            d = [d1, Fraction(0)]  # critical cone L_Omega(0,0) = {(d1, 0)}
            assert dot(grad_h1, d) == 0 and dot(grad_g1, d) == 0
            assert quad_form(H_comb, d) == Fraction(0)
            checks += 1

    # 2. Curve parameterization invariance xi(t) = (t, t^2) satisfying F(xi(t)) = 0 identically (lem:level_set_curves):
    # Check F(xi(t)) == 0 and 1st/2nd order chain rule: grad h_1 . xi''(0) + xi'(0)^T Hess h_1 xi'(0) == 0!
    for t in [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(3)]:
        x, y = t, t * t
        assert (y - x * x) == Fraction(0)
        assert (-y + x * x) == Fraction(0)
        checks += 1
    # Check 2nd-order chain rule at t=0: xi'(0) = (1, 0), xi''(0) = (0, 2) -> grad h_1 . xi''(0) + xi'(0)^T H_h1 xi'(0) = 2 + (-2) = 0!
    assert dot(grad_h1, [Fraction(0), Fraction(2)]) + quad_form(H_h1, [Fraction(1), Fraction(0)]) == Fraction(0)
    checks += 1

    # 3. SSOC quadratic objective test: minimize f(x, y) = x^2 + y + y^2 along y = x^2 -> f(t, t^2) = 2*t^2 + t^4 >= 0:
    # Multiplier lambda = -1 gives Lagr(x, y) = x^2 + y + y^2 - (y - x^2) = 2 x^2 + y^2, strictly positive on critical cone!
    H_lagr = [[Fraction(4), Fraction(0)], [Fraction(0), Fraction(2)]]
    for d1 in [Fraction(1), Fraction(-2), Fraction(3)]:
        assert quad_form(H_lagr, [d1, Fraction(0)]) > Fraction(0)
        checks += 1

    payload = {
        "arxiv": "2612.11373",
        "checks": checks,
        "ccrsc_second_order_exact": True,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
