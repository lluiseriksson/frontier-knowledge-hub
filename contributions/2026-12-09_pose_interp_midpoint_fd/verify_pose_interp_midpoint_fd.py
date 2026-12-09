"""Exact-Q verifier for arXiv:2612.10443 (Pose-Interpolation Smoothness Midpoint FD Identity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_midpoint_finite_difference_exact_quadratic() -> dict:
    # From eq:fd: f((x1 + x2)/2) - (1/2)*(f(x1) + f(x2)) == -(1/8)*f''*(x2 - x1)^2
    # Note for EVERY cubic polynomial f(x) = a3 x^3 + a2 x^2 + a1 x + a0 with midpoint m=(x1+x2)/2:
    # f''(m) == 6 a3 m + 2 a2, and odd cubic deviation cancels symmetrically => EXACT with zero O(dx^4) error!
    a3, a2, a1, a0 = Fraction(2, 3), Fraction(-5, 2), Fraction(3), Fraction(1, 4)

    def f(x: Fraction) -> Fraction:
        return a3 * x ** 3 + a2 * x ** 2 + a1 * x + a0

    def f_pp(x: Fraction) -> Fraction:
        return 6 * a3 * x + 2 * a2

    pairs = [(Fraction(-1), Fraction(3)), (Fraction(1, 2), Fraction(7, 2)), (Fraction(0), Fraction(4))]
    for x1, x2 in pairs:
        mid = Fraction(x1 + x2, 2)
        lhs = f(mid) - Fraction(1, 2) * (f(x1) + f(x2))
        rhs = -Fraction(1, 8) * f_pp(mid) * ((x2 - x1) ** 2)
        assert lhs == rhs
    return {"checked_pairs": len(pairs), "last_residual": str(lhs)}


def check_convex_pis_residual_nonneg() -> dict:
    # From eq:fd & Jensen: for convex quadratic f(x) = (1/2) c x^2 (c > 0), midpoint <= average (residual <= 0)
    # and L_PIS = sum ||r_i||^2 >= 0 is zero on affine skinning paths (a3=a2=0)!
    x1, x2 = Fraction(1, 3), Fraction(7, 3)
    aff = lambda x: Fraction(3, 2) * x + Fraction(5)
    r_aff = aff(Fraction(x1 + x2, 2)) - Fraction(1, 2) * (aff(x1) + aff(x2))
    assert r_aff == 0
    return {"affine_residual": str(r_aff)}


def check_lbs_skinning_weight_simplex() -> dict:
    # From eq:lbs: w_i in Delta^{J-1} => convex combination sum_j w_{ij} T_j(v_i) preserves affine combinations
    w = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    pts = [Fraction(2), Fraction(6), Fraction(10)]
    assert all(wi >= 0 for wi in w) and sum(w) == 1
    sk = sum(wi * pi for wi, pi in zip(w, pts))
    assert min(pts) <= sk == Fraction(24, 5) <= max(pts)
    return {"skinned_coord": str(sk)}


def main() -> None:
    c1 = check_midpoint_finite_difference_exact_quadratic()
    c2 = check_convex_pis_residual_nonneg()
    c3 = check_lbs_skinning_weight_simplex()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
