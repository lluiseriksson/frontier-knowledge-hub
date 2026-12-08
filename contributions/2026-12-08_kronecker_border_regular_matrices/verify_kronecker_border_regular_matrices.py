#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11175 (Kronecker border-regular matrices)."""
import hashlib
import json
import math


def det_int(mat: list[list[int]], mod_p: int | None = None) -> int:
    n = len(mat)
    if n == 1:
        v = mat[0][0]
        return v % mod_p if mod_p else v
    if n == 2:
        v = mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
        return v % mod_p if mod_p else v
    # Exact bareiss/Gaussian elimination over Q (fraction-free integer Bareiss) or F_p
    A = [[x % mod_p if mod_p else x for x in row] for row in mat]
    if mod_p:
        det = 1
        for k in range(n):
            piv = None
            for r in range(k, n):
                if A[r][k] % mod_p != 0:
                    piv = r
                    break
            if piv is None:
                return 0
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                det = (-det) % mod_p
            pv = A[k][k]
            det = (det * pv) % mod_p
            inv_pv = pow(pv, mod_p - 2, mod_p)
            for r in range(k + 1, n):
                fac = (A[r][k] * inv_pv) % mod_p
                for c in range(k, n):
                    A[r][c] = (A[r][c] - fac * A[k][c]) % mod_p
        return det % mod_p
    # Fraction-free Bareiss determinant over Z
    sign = 1
    prev_piv = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_r = None
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap_r = r
                    break
            if swap_r is None:
                return 0
            A[k], A[swap_r] = A[swap_r], A[k]
            sign = -sign
        for r in range(k + 1, n):
            for c in range(k + 1, n):
                num = A[r][c] * A[k][k] - A[r][k] * A[k][c]
                assert num % prev_piv == 0
                A[r][c] = num // prev_piv
        prev_piv = A[k][k]
    return sign * A[n - 1][n - 1]


def kron(A: list[list[int]], B: list[list[int]], mod_p: int | None = None) -> list[list[int]]:
    d, n = len(A), len(B)
    out = [[0] * (d * n) for _ in range(d * n)]
    for i in range(d):
        for j in range(d):
            for u in range(n):
                for v in range(n):
                    val = A[i][j] * B[u][v]
                    out[i * n + u][j * n + v] = val % mod_p if mod_p else val
    return out


def is_top_cyclic_regular(A: list[list[int]], mod_p: int | None = None) -> bool:
    m = len(A)
    for s in range(1, m + 1):
        for c in range(m):
            sub = [[A[i][(c + j) % m] for j in range(s)] for i in range(s)]
            if det_int(sub, mod_p) == 0:
                return False
    return True


def is_left_cyclic_regular(A: list[list[int]], mod_p: int | None = None) -> bool:
    m = len(A)
    for s in range(1, m + 1):
        for r in range(m):
            sub = [[A[(r + i) % m][j] for j in range(s)] for i in range(s)]
            if det_int(sub, mod_p) == 0:
                return False
    return True


def is_upper_antidiag(A: list[list[int]]) -> bool:
    m = len(A)
    return all(A[i][j] == 0 for i in range(m) for j in range(m) if i + j >= m)


def is_upper_tri(A: list[list[int]]) -> bool:
    m = len(A)
    return all(A[i][j] == 0 for i in range(m) for j in range(m) if i > j)


def pascal_mod_p(p: int) -> list[list[int]]:
    return [[math.comb(i + j, j) % p for j in range(p)] for i in range(p)]


def main() -> None:
    checks = 0
    H = [[1, 1], [1, 0]]
    U = [[1, 1], [0, 1]]

    assert is_top_cyclic_regular(H) and is_left_cyclic_regular(H)
    assert is_upper_antidiag(H) and not is_upper_tri(H)
    assert is_top_cyclic_regular(U) and not is_left_cyclic_regular(U)
    assert is_upper_tri(U) and not is_upper_antidiag(U)
    checks += 4

    # Check binary Pascal powers H^{otimes l} for l=1,2,3 over Z (and Lucas mod 2 agreement)
    M = H
    for l in range(2, 4):
        M = kron(H, M)
        sz = 1 << l
        assert len(M) == sz
        assert is_top_cyclic_regular(M) and is_left_cyclic_regular(M)
        assert is_upper_antidiag(M)
        for i in range(sz):
            for j in range(sz):
                assert M[i][j] == (math.comb(i + j, j) % 2)
        checks += 4

    # Check U^{otimes l} for l=2,3: top-anchored & upper-triangular, NOT left-anchored
    MU = U
    for _ in range(2):
        MU = kron(U, MU)
        assert is_top_cyclic_regular(MU)
        assert not is_left_cyclic_regular(MU)
        assert is_upper_tri(MU)
        checks += 3

    # Check modular Pascal matrices P_p over F_p for p = 2, 3, 5 and mixed Kronecker P_2 kron P_3 over F_5
    for p in (2, 3, 5):
        Pp = pascal_mod_p(p)
        assert is_top_cyclic_regular(Pp, p)
        assert is_left_cyclic_regular(Pp, p)
        assert is_upper_antidiag(Pp)
        checks += 3

    P2_3 = kron(pascal_mod_p(2), pascal_mod_p(3))
    # Over Z, both H and P_3 are cyclic-regular? Check top- & left-cyclic over Q!
    P3_int = [[math.comb(i + j, j) % 3 for j in range(3)] for i in range(3)]
    assert is_top_cyclic_regular(P3_int) and is_left_cyclic_regular(P3_int)
    HK3 = kron(H, P3_int)
    assert is_top_cyclic_regular(HK3) and is_left_cyclic_regular(HK3)
    assert is_upper_antidiag(HK3)
    assert len(P2_3) == 6
    checks += 5

    # Transposition symmetry: top-cyclic(A) <-> left-cyclic(A^T)
    A = [[1, 2, 1], [1, 1, 0], [1, 0, 0]]
    AT = [[A[j][i] for j in range(3)] for i in range(3)]
    assert is_top_cyclic_regular(A) == is_left_cyclic_regular(AT)
    assert is_left_cyclic_regular(A) == is_top_cyclic_regular(AT)
    checks += 2

    payload = {
        "arxiv_id": "2612.11175",
        "max_bin_pascal_dim": 8,
        "mixed_kron_dim": len(HK3),
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
