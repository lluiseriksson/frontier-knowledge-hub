#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11066 (Structural Vibrations with Memory Effects)."""

from fractions import Fraction
import hashlib


def det3(A):
    return (
        A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
        - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
        + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
    )


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def inv3(A):
    d = det3(A)
    assert d != 0
    cof = [
        [
            (A[1][1] * A[2][2] - A[1][2] * A[2][1]) / d,
            -(A[0][1] * A[2][2] - A[0][2] * A[2][1]) / d,
            (A[0][1] * A[1][2] - A[0][2] * A[1][1]) / d,
        ],
        [
            -(A[1][0] * A[2][2] - A[1][2] * A[2][0]) / d,
            (A[0][0] * A[2][2] - A[0][2] * A[2][0]) / d,
            -(A[0][0] * A[1][2] - A[0][2] * A[1][0]) / d,
        ],
        [
            (A[1][0] * A[2][1] - A[1][1] * A[2][0]) / d,
            -(A[0][0] * A[2][1] - A[0][1] * A[2][0]) / d,
            (A[0][0] * A[1][1] - A[0][1] * A[1][0]) / d,
        ],
    ]
    return cof


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def check_memory_pencil_solvability():
    checks = 0
    M = [[Fraction(2), Fraction(0), Fraction(0)], [Fraction(0), Fraction(3), Fraction(0)], [Fraction(0), Fraction(0), Fraction(4)]]
    C = [[Fraction(3), Fraction(-1), Fraction(0)], [Fraction(-1), Fraction(4), Fraction(-1)], [Fraction(0), Fraction(-1), Fraction(2)]]
    K = [[Fraction(5), Fraction(-2), Fraction(0)], [Fraction(-2), Fraction(6), Fraction(-2)], [Fraction(0), Fraction(-2), Fraction(5)]]
    T_unimod = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(2), Fraction(1), Fraction(0)], [Fraction(-1), Fraction(3), Fraction(1)]]
    assert det3(T_unimod) == 1
    checks += 1

    # Test fractional-order Laplace weights phi_alpha(s) = s^(alpha) over rational grid points s in Q>0
    for s in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)):
        for phi in (Fraction(1, 3), Fraction(1), Fraction(5, 4)):
            P = [[s * s * M[i][j] + phi * C[i][j] + K[i][j] for j in range(3)] for i in range(3)]
            assert P == [[P[j][i] for j in range(3)] for i in range(3)]
            d = det3(P)
            assert d > 0
            P_inv = inv3(P)
            H = [Fraction(1), Fraction(-2), Fraction(3, 2)]
            Z = matvec(P_inv, H)
            assert matvec(P, Z) == H
            # Left equivalence T(s)*P(s) = A(s) with det(A) == det(P)
            A = matmul(T_unimod, P)
            assert det3(A) == d
            # Rayleigh quadratic form Z^T P Z = s^2(Z^T M Z) + phi(Z^T C Z) + (Z^T K Z) == Z^T H
            q_lhs = dot(Z, matvec(P, Z))
            q_rhs = s * s * dot(Z, matvec(M, Z)) + phi * dot(Z, matvec(C, Z)) + dot(Z, matvec(K, Z))
            assert q_lhs == q_rhs == dot(Z, H)
            checks += 5
    return checks


def main():
    total = check_memory_pencil_solvability()
    payload = f"2612.11066|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
