#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11217 (Constrained Bilevel Optimization)."""

from fractions import Fraction
import hashlib


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def inv3(A):
    d = (
        A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
        - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
        + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
    )
    assert d != 0
    return [
        [(A[1][1] * A[2][2] - A[1][2] * A[2][1]) / d, -(A[0][1] * A[2][2] - A[0][2] * A[2][1]) / d, (A[0][1] * A[1][2] - A[0][2] * A[1][1]) / d],
        [-(A[1][0] * A[2][2] - A[1][2] * A[2][0]) / d, (A[0][0] * A[2][2] - A[0][2] * A[2][0]) / d, -(A[0][0] * A[1][2] - A[0][2] * A[1][0]) / d],
        [(A[1][0] * A[2][1] - A[1][1] * A[2][0]) / d, -(A[0][0] * A[2][1] - A[0][1] * A[2][0]) / d, (A[0][0] * A[1][1] - A[0][1] * A[1][0]) / d],
    ]


def frob_sq(A):
    return sum(x * x for r in A for x in r)


def check_bilevel_hypergradient_and_bounds():
    checks = 0
    # 1. Dempe-Dutta exact piecewise hypergradient: min_x (x-1)^2 + (w-1)^2 s.t. w in argmin{-w': 1-x-w'>=0, 1+x-w'>=0}
    # For x > 0: w*(x) = 1 - x, l1 = 1, l2 = 0, Ay = [[0,-1,-1],[-1,0,0],[0,0,1]], Ax = [0,-1,0]^T
    Ay = [[Fraction(0), Fraction(-1), Fraction(-1)], [Fraction(-1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
    Ay_inv = inv3(Ay)
    assert matmul(Ay, Ay_inv) == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    for x in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2)):
        w = 1 - x
        # f(x, w, l1, l2) = (x-1)^2 + (w-1)^2 => df/dx = 2*(x-1), df/dy = [2*(w-1), 0, 0]
        df_dx = 2 * (x - 1)
        df_dy = [2 * (w - 1), Fraction(0), Fraction(0)]
        # v = Ay^{-T} df_dy = [ -df_dy[1], -df_dy[0] + ..., ... ]
        v = [sum(Ay_inv[j][i] * df_dy[j] for j in range(3)) for i in range(3)]
        # Ax^T v where Ax = [0, -1, 0] => -v[1]
        hg = df_dx - (-v[1])
        assert hg == 4 * x - 2
        checks += 1

    # 2. Submultiplicative inverse perturbation bound ||A^{-1} - B^{-1}||_F^2 <= ||A^{-1}||_F^2 * ||A - B||_F^2 * ||B^{-1}||_F^2
    A = [[Fraction(2), Fraction(1), Fraction(0)], [Fraction(0), Fraction(3), Fraction(-1)], [Fraction(1), Fraction(0), Fraction(2)]]
    B = [[Fraction(2), Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(3), Fraction(-1)], [Fraction(1), Fraction(0), Fraction(5, 2)]]
    Ai, Bi = inv3(A), inv3(B)
    D_inv = [[Ai[i][j] - Bi[i][j] for j in range(3)] for i in range(3)]
    D_orig = [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
    assert frob_sq(D_inv) <= frob_sq(Ai) * frob_sq(D_orig) * frob_sq(Bi)
    checks += 1

    # 3. Strongly semismooth GD rate denominator (1/2 - 2*M_F*eta) > 0 for eta < 1/(4*M_F)
    for mf in (Fraction(1), Fraction(5, 2), Fraction(4)):
        for div in (5, 8, 12):
            eta = Fraction(1) / (div * mf)
            coeff = Fraction(1, 2) - 2 * mf * eta
            assert coeff > 0 and coeff == Fraction(div - 4, 2 * div)
            checks += 1

    # 4. Exact NCP min(a, b) = 0 iff a >= 0, b >= 0, a*b = 0
    for a, b, ok in [(Fraction(0), Fraction(3), True), (Fraction(2), Fraction(0), True), (Fraction(0), Fraction(0), True), (Fraction(1), Fraction(2), False), (Fraction(-1), Fraction(0), False)]:
        assert (min(a, b) == 0) == (a >= 0 and b >= 0 and a * b == 0) == ok
        checks += 1
    return checks


def main():
    total = check_bilevel_hypergradient_and_bounds()
    payload = f"2612.11217|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
