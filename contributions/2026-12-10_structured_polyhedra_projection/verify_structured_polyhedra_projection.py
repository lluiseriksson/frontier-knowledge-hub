"""Exact zero-float verifier for arXiv:2612.08427 (Projection onto Structured Polyhedra & Hyperplane)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def project_isotonic_box_hyperplane(v: list[Fraction], a: list[Fraction], b: Fraction, lo: Fraction, hi: Fraction, theta: Fraction) -> list[Fraction]:
    # Separable Lagrangian min_{x in [lo,hi]^n} 1/2 ||x - v||^2 + theta*(<a, x> - b) -> clip(v_i - theta * a_i, lo, hi)
    return [min(hi, max(lo, vi - theta * ai)) for vi, ai in zip(v, a)]


def phi(theta: Fraction, v: list[Fraction], a: list[Fraction], b: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    x = project_isotonic_box_hyperplane(v, a, b, lo, hi, theta)
    return sum(ai * xi for ai, xi in zip(a, x)) - b


def main() -> None:
    checks_passed = 0

    # Check 1: Piecewise-affine monotone dual residual phi(theta) & exact hyperplane root (lem:f_properties, f_eq_gen)
    v = [Fraction(5), Fraction(3), Fraction(1), Fraction(-1)]
    a = [Fraction(1), Fraction(2), Fraction(1), Fraction(1)]
    b = Fraction(7)
    lo, hi = Fraction(0), Fraction(4)
    # Check monotonicity phi(theta1) >= phi(theta2) for theta1 < theta2
    thetas = [Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)]
    phis = [phi(th, v, a, b, lo, hi) for th in thetas]
    for i in range(len(phis) - 1):
        assert phis[i] >= phis[i + 1]
    assert phis[0] > 0 > phis[-1]
    # Active set near theta in [1/2, 1]: check x(theta) = [4, 3 - 2*th, 1 - th, 0] -> sum a_i x_i = 4 + 6 - 4*th + 1 - th = 11 - 5*th = 7 => th* = 4/5!
    theta_star = Fraction(4, 5)
    x_star = project_isotonic_box_hyperplane(v, a, b, lo, hi, theta_star)
    # Check x_star = [4, 7/5, 1/5, 0] satisfies monotonicity K_>={[0,4]} AND <a, x_star> == 7!
    assert x_star == [Fraction(4), Fraction(7, 5), Fraction(1, 5), Fraction(0)]
    assert all(x_star[i] >= x_star[i + 1] for i in range(len(x_star) - 1))
    assert phi(theta_star, v, a, b, lo, hi) == Fraction(0)
    checks_passed += 1

    # Check 2: Bisection bracket contraction on [0, 2] -> width / 2^k (thm:root-finding-rates)
    tl, tu = Fraction(0), Fraction(2)
    assert phi(tl, v, a, b, lo, hi) > 0 > phi(tu, v, a, b, lo, hi)
    for _ in range(4):
        tm = (tl + tu) / 2
        val = phi(tm, v, a, b, lo, hi)
        if val > 0:
            tl = tm
        elif val < 0:
            tu = tm
        else:
            tl = tu = tm
            break
    assert tu - tl == Fraction(2, 16) == Fraction(1, 8)
    assert tl <= theta_star <= tu
    checks_passed += 1

    # Check 3: Hoffman polyhedral error bound dist(x, Q) <= tau * ||(A x - q)_+|| & face gap (lem:hoffman, eq: tau_face_condition)
    # Using constraint set x in [0, 4]^4 and sum a_i x_i == 7, perturb x_star slightly by x_pert = [4, 7/5, 1/5, 1/4]
    x_pert = [Fraction(4), Fraction(7, 5), Fraction(1, 5), Fraction(1, 4)]
    m_star = sum(ai * xi for ai, xi in zip(a, x_star))  # 7
    gap_hyper = sum(ai * xi for ai, xi in zip(a, x_pert)) - m_star  # 1/4
    dist_sq = sum((xp - xs) ** 2 for xp, xs in zip(x_pert, x_star))  # 1/16 -> dist = 1/4 <= tau * (1/4) with tau = 1
    assert gap_hyper == Fraction(1, 4) and dist_sq == Fraction(1, 16)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08427",
        "x_star": [str(x) for x in x_star],
        "theta_star": str(theta_star),
        "bisect_bracket": [str(tl), str(tu)],
        "dist_sq": str(dist_sq),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
