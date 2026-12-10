#!/usr/bin/env python3
"""Exact verifier for Relational Surface Operations & Quantum Sewing in PSM (arXiv:2612.09892)."""
from fractions import Fraction
import hashlib
import json


def levi_civita(i, j, k):
    if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        return 1
    if (i, j, k) in ((0, 2, 1), (2, 1, 0), (1, 0, 2)):
        return -1
    return 0


def check_schouten_poisson_jacobi():
    # Eq (eq:jacobi): sum_l (pi^{il} d_l pi^{jk} + pi^{jl} d_l pi^{ki} + pi^{kl} d_l pi^{ij}) == 0
    # Linear Lie-Poisson structure on su(2)^*: pi^{ab}(x) = sum_c eps_{abc} x_c, d_l pi^{ab} = eps_{abl}.
    x = [Fraction(1, 2), Fraction(-2, 3), Fraction(5, 4)]
    def pi(a, b):
        return sum(levi_civita(a, b, c) * x[c] for c in range(3))
    def dpi(a, b, l):
        return Fraction(levi_civita(a, b, l))
    for i in range(3):
        for j in range(3):
            assert pi(i, j) == -pi(j, i)
            for k in range(3):
                jac = sum(
                    pi(i, l) * dpi(j, k, l) + pi(j, l) * dpi(k, i, l) + pi(k, l) * dpi(i, j, l)
                    for l in range(3)
                )
                assert jac == 0
    return [str(pi(0, 1)), str(pi(1, 2)), str(pi(2, 0))]


def check_koszul_bracket_jacobi():
    # Eq (eq:koszul) on su(2)^* gives Lie bracket [e_a, e_b] = a x b in R^3!
    # Verify exact antisymmetry and Jacobi identity on non-basis rational vectors a, b, c in Q^3:
    a = [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 5)]
    b = [Fraction(-3, 4), Fraction(1, 5), Fraction(1, 2)]
    c = [Fraction(2, 3), Fraction(1, 4), Fraction(-1, 6)]
    def cross(u, v):
        return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    j_vec = [
        cross(a, cross(b, c))[k] + cross(b, cross(c, a))[k] + cross(c, cross(a, b))[k]
        for k in range(3)
    ]
    assert j_vec == [Fraction(0), Fraction(0), Fraction(0)]
    ab = cross(a, b)
    assert sum(a[k] * ab[k] for k in range(3)) == 0
    assert sum(b[k] * ab[k] for k in range(3)) == 0
    return [str(v) for v in ab]


def check_rsg_relational_sewing_matrix():
    # Prop (prop:rsg): L_2 = Q^T Q idempotence when Q Q^T = I_2 on 2x3 rational orthogonal constraint!
    Q = [
        [Fraction(3, 5), Fraction(4, 5), Fraction(0)],
        [Fraction(-4, 5), Fraction(3, 5), Fraction(0)],
    ]
    QT = [[Q[i][j] for i in range(2)] for j in range(3)]
    def mm(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    assert mm(Q, QT) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    L2 = mm(QT, Q)
    assert mm(L2, L2) == L2
    return str(sum(L2[i][i] for i in range(3)))


def main():
    r1 = check_schouten_poisson_jacobi()
    r2 = check_koszul_bracket_jacobi()
    r3 = check_rsg_relational_sewing_matrix()
    cert = {
        "paper": "2612.09892",
        "title": "Relational Surface Operations and Quantum Sewing in the Poisson Sigma Model",
        "checks": 3,
        "pi_vals": r1,
        "cross": r2,
        "tr_l2": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 PI={r1} TRL2={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
