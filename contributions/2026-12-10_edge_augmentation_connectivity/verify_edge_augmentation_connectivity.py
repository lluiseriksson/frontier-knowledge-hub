"""Exact rational verifier for matrix parallel sums A:B, variational form min(x^T A x + y^T B y), graph Laplacian monotonicity, and trace rounding (arXiv:2612.09517)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_inv(M: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(M)
    aug = [row[:] + [Fraction(1) if i == j else Fraction(0) for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        aug[col] = [v / div for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def quad(M: list[list[Fraction]], v: list[Fraction]) -> Fraction:
    return sum(v[i] * M[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


def mat_vec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def main() -> None:
    checks = 0

    # Check 1: eq:parallel-sum, eq:parallel-sum-upper-bound, eq:parallel-variational on 3x3 SPD matrices
    A = [
        [Fraction(4), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(3), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(2)],
    ]
    B = [
        [Fraction(3), Fraction(-1), Fraction(1)],
        [Fraction(-1), Fraction(5), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(4)],
    ]
    inv_AB = mat_inv(mat_add(A, B))
    P1 = mat_mul(mat_mul(A, inv_AB), B)
    P2 = mat_sub(A, mat_mul(mat_mul(A, inv_AB), A))
    P3 = mat_sub(B, mat_mul(mat_mul(B, inv_AB), B))
    assert P1 == P2 == P3

    z = [Fraction(2), Fraction(-1), Fraction(3)]
    val_parallel = quad(P1, z)
    assert val_parallel <= quad(A, z) and val_parallel <= quad(B, z)
    x_star = mat_vec(inv_AB, mat_vec(B, z))
    y_star = mat_vec(inv_AB, mat_vec(A, z))
    assert [x_star[i] + y_star[i] for i in range(3)] == z
    assert quad(A, x_star) + quad(B, y_star) == val_parallel
    dx = [Fraction(1, 3), Fraction(-1, 2), Fraction(1, 4)]
    x_pert = [x_star[i] + dx[i] for i in range(3)]
    y_pert = [y_star[i] - dx[i] for i in range(3)]
    assert quad(A, x_pert) + quad(B, y_pert) > val_parallel
    checks += 1

    # Check 2: eq:discrete_obj graph Laplacian augmentation monotonicity P_4 -> C_4
    def laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[Fraction]]:
        L = [[Fraction(0)] * n for _ in range(n)]
        for u, v in edges:
            L[u][u] += 1
            L[v][v] += 1
            L[u][v] -= 1
            L[v][u] -= 1
        return L

    L_P4 = laplacian(4, [(0, 1), (1, 2), (2, 3)])
    L_e14 = laplacian(4, [(0, 3)])
    L_C4 = mat_add(L_P4, L_e14)
    assert L_C4 == laplacian(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    v_test = [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)]
    assert sum(v_test) == 0
    assert mat_vec(L_C4, v_test) == [Fraction(2) * vi for vi in v_test]
    ray_P4 = quad(L_P4, v_test) / sum(vi * vi for vi in v_test)
    ray_C4 = quad(L_C4, v_test) / sum(vi * vi for vi in v_test)
    assert ray_P4 == Fraction(1) and ray_C4 == Fraction(2)
    checks += 1

    # Check 3: lem:rounding & eq:rounding-conclusion trace factor (r/(k+b) - 1)
    for r, k, b in ((5, 4, 2), (3, 6, 1), (7, 5, 2)):
        coeff = Fraction(r, k + b) - 1
        assert coeff <= 0
    b_03 = [Fraction(1), Fraction(0), Fraction(0), Fraction(-1)]
    B_03 = [[b_03[i] * b_03[j] for j in range(4)] for i in range(4)]
    assert B_03 == L_e14
    assert sum(B_03[i][i] for i in range(4)) == 2
    checks += 1

    payload = {
        "par_sum_z": str(val_parallel),
        "ray_C4": str(ray_C4),
        "round_5_4_2": str(Fraction(5, 6) - 1),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
