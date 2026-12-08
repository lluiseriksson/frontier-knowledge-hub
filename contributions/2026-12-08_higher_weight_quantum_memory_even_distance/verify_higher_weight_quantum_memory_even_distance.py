"""Zero-float F_2 verification for arXiv:2612.11714 (Even Distance Quantum Memories)."""
from __future__ import annotations

import hashlib
import json


def make_shift(l: int, m: int, s: int, u: int, v: int) -> list[list[int]]:
    # Group Gamma = Z^2 / <(l, s), (0, m)> of order l * m
    # Normal form for (a, b): shift a into [0, l-1] via q*(l, s) subtraction, then b mod m
    def canon(a: int, b: int) -> int:
        q, a_rem = divmod(a, l)
        b_rem = (b - q * s) % m
        return a_rem * m + b_rem

    n = l * m
    mat = [[0] * n for _ in range(n)]
    for a in range(l):
        for b in range(m):
            r = a * m + b
            q = canon(a + u, b + v)
            mat[r][q] = 1
    return mat


def mat_add_f2(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    return [[A[i][j] ^ B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul_f2(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    r, k, c = len(A), len(B), len(B[0])
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        for t in range(k):
            if A[i][t]:
                for j in range(c):
                    out[i][j] ^= B[t][j]
    return out


def mat_T(A: list[list[int]]) -> list[list[int]]:
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def hstack(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    return [A[i] + B[i] for i in range(len(A))]


def f2_nullspace(H: list[list[int]]) -> list[list[int]]:
    rows = [r[:] for r in H]
    m = len(rows)
    n = len(rows[0])
    piv_cols = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(m):
            if i != r and rows[i][c]:
                rows[i] = [rows[i][j] ^ rows[r][j] for j in range(n)]
        piv_cols.append((r, c))
        r += 1
    piv_set = {c for _, c in piv_cols}
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for pr, pc in piv_cols:
            vec[pc] = rows[pr][fc]
        basis.append(vec)
    return basis


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Twisted torus quotients Gamma = Z^2 / <(l,s), (0,m)>
    # Check odd supports |F|=3, |G|=3 yield even weight basis & zero H_X H_Z^T
    configs = [
        (3, 3, 1, [(0, 0), (1, 0), (0, 1)], [(0, 0), (0, 2), (2, 1)]),
        (4, 3, 2, [(0, 0), (1, 0), (2, 1)], [(0, 0), (0, 1), (1, 2)]),
    ]
    for l, m, s, supp_F, supp_G in configs:
        n = l * m
        A = [[0] * n for _ in range(n)]
        for u, v in supp_F:
            A = mat_add_f2(A, make_shift(l, m, s, u, v))
        B = [[0] * n for _ in range(n)]
        for u, v in supp_G:
            B = mat_add_f2(B, make_shift(l, m, s, u, v))

        # Check commutation A*B == B*A and CSS orthogonality H_X * H_Z^T == 0
        assert mat_mul_f2(A, B) == mat_mul_f2(B, A)
        HX = hstack(A, B)
        HZ = hstack(mat_T(B), mat_T(A))
        prod = mat_mul_f2(HX, mat_T(HZ))
        assert all(prod[i][j] == 0 for i in range(n) for j in range(n))
        checks += 2

        # Check thm:evendistance: every vector in ker(HX) and ker(HZ) has EVEN Hamming weight!
        for H in (HX, HZ):
            ker = f2_nullspace(H)
            assert len(ker) > 0
            for vec in ker:
                assert sum(vec) % 2 == 0
            checks += len(ker)

        # Also check summing all rows of A yields all-1s (and all rows of B yields all-1s) when odd support!
        col_sum_A = [sum(A[r][c] for r in range(n)) % 2 for c in range(n)]
        col_sum_B = [sum(B[r][c] for r in range(n)) % 2 for c in range(n)]
        assert all(x == 1 for x in col_sum_A) and all(x == 1 for x in col_sum_B)
        checks += 2

    certs.append({"group_orders": "9,12", "even_weight": "verified", "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
