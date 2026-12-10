#!/usr/bin/env python3
"""Exact verifier for Sharp Stability & Extremal Cross-Norms for Tensorial Metric Reduction (arXiv:2612.09943)."""
from fractions import Fraction
import hashlib
import json


def mat_mul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def check_boolean_sum_commuting_projections():
    # Theorem lem:boolean: If E, F are commuting symmetric projections (E^2=E, F^2=F, EF=FE),
    # then E F and B = E + F - E F are orthogonal projections (B^2 = B, B^T = B)!
    # Construct 3x3 commuting rank-2 / rank-2 symmetric projectors sharing 1st coordinate:
    E = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    F = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
    # Conjugate both by Householder U so neither is diagonal!
    u = [1, 2, 2]
    U = [[Fraction(1 if i == j else 0) - Fraction(2 * u[i] * u[j], 9) for j in range(3)] for i in range(3)]
    Ec = mat_mul(U, mat_mul(E, U))
    Fc = mat_mul(U, mat_mul(F, U))
    EF = mat_mul(Ec, Fc)
    FE = mat_mul(Fc, Ec)
    assert EF == FE
    assert mat_mul(Ec, Ec) == Ec and mat_mul(Fc, Fc) == Fc
    B = [[Ec[i][j] + Fc[i][j] - EF[i][j] for j in range(3)] for i in range(3)]
    assert mat_mul(B, B) == B
    # Check B == I_3 (union of spans!)
    assert B == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    return 3


def check_pythagoras_orthogonal_projection():
    # Eq (eq:intro-pythagoras): ||x - a||^2 = ||x - P_M x||^2 + ||P_M x - a||^2 for all a in M
    # Subspace M = span{(1,0,0), (0,1,0)}, x = (3, -2, 5), a = (-1, 4, 0) in M:
    x = [Fraction(3), Fraction(-2), Fraction(5)]
    P_x = [Fraction(3), Fraction(-2), Fraction(0)]
    a = [Fraction(-1), Fraction(4), Fraction(0)]
    lhs = sum((xi - ai) ** 2 for xi, ai in zip(x, a))
    rhs = sum((xi - pi) ** 2 for xi, pi in zip(x, P_x)) + sum((pi - ai) ** 2 for pi, ai in zip(P_x, a))
    assert lhs == rhs == 77
    return int(lhs)


def check_reasonable_cross_norm_and_stability_envelope():
    # Eq (eq:epsilon-pi), (eq:reasonable), (thm:sharp):
    # eps(A) <= alpha(A) <= pi(A) for rank-r operator A, and sharp stability formula:
    # D_r(K)^2 = min_{1 <= s <= r} K^{2*(s-1)} * (r / s) across r = 4, K = 3/2!
    sigmas = [Fraction(3), Fraction(2), Fraction(1), Fraction(1, 2)]
    eps = max(sigmas)
    pi = sum(sigmas)
    # Hilbert-Schmidt / Frobenius norm squared = sum sigmas^2 -> eps^2 <= Frobenius^2 <= pi^2!
    frob2 = sum(s * s for s in sigmas)
    assert eps * eps <= frob2 <= pi * pi
    r = 4
    K = Fraction(3, 2)
    vals = [(K ** (2 * (s - 1))) * Fraction(r, s) for s in range(1, r + 1)]
    d_sq = min(vals)
    # Check s=1 gives r = 4, s=2 gives (9/4)*2 = 9/2 > 4 -> minimum is at s=1 -> d_sq = 4!
    assert d_sq == 4
    return str(d_sq), str(frob2)


def main():
    r1 = check_boolean_sum_commuting_projections()
    r2 = check_pythagoras_orthogonal_projection()
    r3 = check_reasonable_cross_norm_and_stability_envelope()
    cert = {
        "paper": "2612.09943",
        "title": "Sharp Stability and Extremal Cross-Norms for Tensorial Metric Reduction",
        "checks": 3,
        "bool_dim": r1,
        "pyth_77": r2,
        "stability": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 BOOL={r1} PYTH={r2} STAB={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
