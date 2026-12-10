"""Exact zero-float verifier for arXiv:2612.09342 (Conservative Landau Particle Method)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def proj_matrix(u: list[Fraction]) -> list[list[Fraction]]:
    """Cleared Landau projection kernel M(u) = |u|^2 I - u u^T (3x3 exact rationals)."""
    u2 = sum(c * c for c in u)
    return [[(u2 if i == j else Fraction(0)) - u[i] * u[j] for j in range(3)] for i in range(3)]


def matvec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def main() -> None:
    checks = 0

    # Check 1: eq:diff-adv Landau kernel M(u) = |u|^2 I - u u^T annihilates u & PSD M(u)v . v == |u|^2|v|^2 - (u.v)^2 >= 0
    u = [Fraction(1), Fraction(-2), Fraction(2)]  # |u|^2 = 9
    M = proj_matrix(u)
    assert matvec(M, u) == [Fraction(0), Fraction(0), Fraction(0)]
    v = [Fraction(3), Fraction(1), Fraction(-1)]
    mv = matvec(M, v)
    quad = sum(vi * mvi for vi, mvi in zip(v, mv))
    u2 = sum(c * c for c in u)
    v2 = sum(c * c for c in v)
    uv = sum(ui * vi for ui, vi in zip(u, v))
    assert quad == u2 * v2 - uv * uv >= Fraction(0)
    checks += 1

    # Check 2: eq:particle-ADC matrix C(V) row-sum 0, symmetry, and Laplacian quadratic form >= 0
    # 3 particles with symmetric scalar interaction weights w_ij = w_ji
    N = 3
    W = [
        [Fraction(0), Fraction(3, 4), Fraction(1, 2)],
        [Fraction(3, 4), Fraction(0), Fraction(5, 8)],
        [Fraction(1, 2), Fraction(5, 8), Fraction(0)],
    ]
    C = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        C[i][i] = Fraction(sum(W[i][j] for j in range(N) if j != i), N)
        for j in range(N):
            if j != i:
                C[i][j] = -Fraction(W[i][j], N)
        assert sum(C[i]) == Fraction(0)
    for i in range(N):
        for j in range(N):
            assert C[i][j] == C[j][i]
    x = [Fraction(1, 2), Fraction(-1, 3), Fraction(5, 4)]
    quad_C = sum(x[i] * C[i][j] * x[j] for i in range(N) for j in range(N))
    laplacian_sum = Fraction(1, N) * sum(W[i][j] * (x[i] - x[j]) ** 2 for i in range(N) for j in range(i + 1, N))
    assert quad_C == laplacian_sum >= Fraction(0)
    checks += 1

    # Check 3: Momentum conservation under antisymmetric drift sum_i A_i == 0
    K_antisym = [
        [Fraction(0), Fraction(2, 5), Fraction(-1, 5)],
        [Fraction(-2, 5), Fraction(0), Fraction(3, 5)],
        [Fraction(1, 5), Fraction(-3, 5), Fraction(0)],
    ]
    A_vec = [Fraction(sum(K_antisym[i][j] for j in range(N) if j != i), N) for i in range(N)]
    assert sum(A_vec) == Fraction(0)
    checks += 1

    payload = {
        "quad_M": str(quad),
        "quad_C": str(quad_C),
        "A0": str(A_vec[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
