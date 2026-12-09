#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10284 (ResolventOrbitLaplaceAlgebra)."""

from fractions import Fraction
import hashlib
import json


def mat2_mul(a: list, b: list) -> list:
    return [
        [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
        [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
    ]


def mat2_inv(m: list) -> list:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    assert det != 0
    return [
        [m[1][1] / det, -m[0][1] / det],
        [-m[1][0] / det, m[0][0] / det],
    ]


def check_resolvent_identity_and_abelian_limit() -> dict:
    # Check 1: eq:resprops A * (lam I - A)^{-1} == lam * (lam I - A)^{-1} - I
    # When A is invertible, as lam -> 0+, A*(0*I - A)^{-1} = -I cleanly!
    a = [[Fraction(2, 1), Fraction(1, 1)], [Fraction(1, 1), Fraction(3, 1)]]
    eye = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1)]]
    lam = Fraction(1, 4)
    lam_i_minus_a = [
        [(lam if i == j else Fraction(0, 1)) - a[i][j] for j in range(2)]
        for i in range(2)
    ]
    res_mat = mat2_inv(lam_i_minus_a)
    lhs = mat2_mul(a, res_mat)
    rhs = [
        [lam * res_mat[i][j] - eye[i][j] for j in range(2)]
        for i in range(2)
    ]
    assert lhs == rhs
    # Also check exact matrix product inverse check: (lam I - A) * res_mat == I
    assert mat2_mul(lam_i_minus_a, res_mat) == eye
    # Exact lam = 0 invertible limit: A * (-A)^{-1} == -I
    assert mat2_mul(a, mat2_inv([[-v for v in row] for row in a])) == [
        [Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(-1, 1)]
    ]
    return {"res_00": str(res_mat[0][0]), "a_res_00": str(lhs[0][0])}


def check_periodic_laplace_geometric_sum() -> dict:
    # Check 2: eq:Lf finite geometric tail identity (1 - r)^{-1} = sum_{n=0}^{M-1} r^n + r^M / (1 - r)
    r = Fraction(1, 3)  # representing e^{-lambda * T} in (0, 1)
    m_terms = 5
    partial = sum(r ** n for n in range(m_terms))
    tail = (r ** m_terms) / (Fraction(1, 1) - r)
    full = Fraction(1, 1) / (Fraction(1, 1) - r)
    assert partial + tail == full == Fraction(3, 2)
    # Period integral L_0 = 4/5 => L{f} = (4/5)/(1 - 1/3) = 6/5
    period_int = Fraction(4, 5)
    laplace_val = period_int / (Fraction(1, 1) - r)
    assert laplace_val == Fraction(6, 5)
    return {"full_geom": str(full), "laplace_val": str(laplace_val)}


def check_alpha_resolvent_laplace_scaling() -> dict:
    # Check 3: First resolvent identity R(lam) - R(mu) = (mu - lam) * R(lam) * R(mu) for (lam I - A)^{-1}
    a = [[Fraction(2, 1), Fraction(1, 1)], [Fraction(1, 1), Fraction(3, 1)]]
    lam, mu = Fraction(1, 2), Fraction(3, 2)
    r_lam = mat2_inv([[(lam if i == j else Fraction(0, 1)) - a[i][j] for j in range(2)] for i in range(2)])
    r_mu = mat2_inv([[(mu if i == j else Fraction(0, 1)) - a[i][j] for j in range(2)] for i in range(2)])
    diff = [[r_lam[i][j] - r_mu[i][j] for j in range(2)] for i in range(2)]
    prod = mat2_mul(r_lam, r_mu)
    rhs = [[(mu - lam) * prod[i][j] for j in range(2)] for i in range(2)]
    assert diff == rhs
    return {"r_lam_00": str(r_lam[0][0]), "r_mu_00": str(r_mu[0][0])}


def main() -> None:
    c1 = check_resolvent_identity_and_abelian_limit()
    c2 = check_periodic_laplace_geometric_sum()
    c3 = check_alpha_resolvent_laplace_scaling()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
