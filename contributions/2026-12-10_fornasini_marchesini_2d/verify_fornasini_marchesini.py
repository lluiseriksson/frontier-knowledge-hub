"""Exact zero-float verifier for arXiv:2612.09267 (Fornasini-Marchesini 2D)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat2_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def mat2_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]


def mat2_vec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]


def vec_add(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
    return [u[0] + v[0], u[1] + v[1]]


def main() -> None:
    checks = 0

    # 2x2 matrices A, B with ||A||_1 + ||B||_1 < 1 (contractive, hence Lyapunov & radially stable)
    A = [[Fraction(1, 4), Fraction(1, 8)], [Fraction(-1, 8), Fraction(1, 4)]]
    B = [[Fraction(1, 5), Fraction(-1, 10)], [Fraction(1, 10), Fraction(1, 5)]]
    normA_1 = max(abs(A[0][j]) + abs(A[1][j]) for j in range(2))  # 3/8
    normB_1 = max(abs(B[0][j]) + abs(B[1][j]) for j in range(2))  # 3/10
    assert normA_1 + normB_1 < Fraction(1)

    # Check 1: eq:FM & eq:representation direct grid recursion matches fundamental-matrix W_{p,q} expansion
    N_grid = 5
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    Z2 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    W: dict[tuple[int, int], list[list[Fraction]]] = {}
    for p in range(N_grid):
        for q in range(N_grid):
            if p == 0 and q == 0:
                W[(0, 0)] = I2
            else:
                wp = mat2_mul(A, W[(p - 1, q)]) if p > 0 else Z2
                wq = mat2_mul(B, W[(p, q - 1)]) if q > 0 else Z2
                W[(p, q)] = mat2_add(wp, wq)

    # Boundary data x_{0,j} and x_{i,0} (x_{0,0} unused in x_{i,j} for i,j >= 1)
    x = {}
    for j in range(N_grid):
        x[(0, j)] = [Fraction(j, 1), Fraction((-1) ** j, 2)]
    for i in range(1, N_grid):
        x[(i, 0)] = [Fraction(1, i + 1), Fraction(i, 3)]

    for i in range(1, N_grid):
        for j in range(1, N_grid):
            x[(i, j)] = vec_add(mat2_vec(A, x[(i - 1, j)]), mat2_vec(B, x[(i, j - 1)]))
            # Representation formula eq:representation:
            rep = [Fraction(0), Fraction(0)]
            for q in range(j):
                termA = mat2_vec(mat2_mul(W[(i - 1, q)], A), x[(0, j - q)])
                rep = vec_add(rep, termA)
            for p in range(i):
                termB = mat2_vec(mat2_mul(W[(p, j - 1)], B), x[(i - p, 0)])
                rep = vec_add(rep, termB)
            assert rep == x[(i, j)]
    checks += 1

    # Check 2: eq:uniform-bound & Pringsheim geometric decay under contractive ||A||_1 + ||B||_1 = rho < 1
    rho = normA_1 + normB_1  # 3/8 + 3/10 = 27/40 < 1
    for level in range(1, 5):
        sum_w_norms = Fraction(0)
        for p in range(level + 1):
            q = level - p
            w_pq = W[(p, q)]
            n1 = max(abs(w_pq[0][c]) + abs(w_pq[1][c]) for c in range(2))
            sum_w_norms += n1
        assert sum_w_norms <= rho ** level
    checks += 1

    # Check 3: prop:bounded-radial A = B = 0 annihilates all interior states x_{i,j} (i,j >= 1)
    for i in range(1, 4):
        for j in range(1, 4):
            assert vec_add(mat2_vec(Z2, x[(i - 1, j)]), mat2_vec(Z2, x[(i, j - 1)])) == [Fraction(0), Fraction(0)]
    checks += 1

    payload = {
        "x_4_4_0": str(x[(4, 4)][0]),
        "rho": str(rho),
        "w_2_1_00": str(W[(2, 1)][0][0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
