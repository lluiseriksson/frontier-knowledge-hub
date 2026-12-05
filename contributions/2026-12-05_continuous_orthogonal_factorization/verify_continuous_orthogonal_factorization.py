#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.27838 (Huang-Tran Continuous Orthogonal Factorization)."""

from __future__ import annotations

import hashlib
import sympy as sp


def S_mat(m: int) -> sp.Matrix:
    if m % 2 == 0:
        n = m // 2
        Z = sp.zeros(n, n)
        I = sp.eye(n)
        return sp.BlockMatrix([[Z, I], [I, Z]]).as_explicit()
    else:
        n = m // 2
        Z = sp.zeros(n, n)
        I = sp.eye(n)
        z_col = sp.zeros(n, 1)
        z_row = sp.zeros(1, n)
        return sp.BlockMatrix([[Z, z_col, I], [z_row, sp.Matrix([[1]]), z_row], [I, z_col, Z]]).as_explicit()


def main() -> None:
    checks = 0
    records: list[str] = []
    a, b = sp.symbols("a b")

    # 1. Even cases m = 4, 6 (n = 2, 3): verify K_ij(a), F_ij(a), G_ij(a) satisfy M^T S M = S, det = 1, homomorphisms
    for n in (2, 3):
        S = S_mat(2 * n)
        assert S.det() == (-1) ** n
        I = sp.eye(n)
        Z = sp.zeros(n, n)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                E_ij = sp.zeros(n, n)
                E_ij[i, j] = 1
                E_ji = sp.zeros(n, n)
                E_ji[j, i] = 1
                K = sp.BlockMatrix([[I + a * E_ij, Z], [Z, I - a * E_ji]]).as_explicit()
                F = sp.BlockMatrix([[I, Z], [a * (E_ij - E_ji), I]]).as_explicit()
                G = sp.BlockMatrix([[I, a * (E_ij - E_ji)], [Z, I]]).as_explicit()
                for name, M in [("K", K), ("F", F), ("G", G)]:
                    assert sp.simplify(M.T * S * M - S) == sp.zeros(2 * n, 2 * n), (n, name)
                    assert sp.simplify(M.det() - 1) == 0
                    # Group law M(a)*M(b) == M(a+b)
                    assert sp.simplify(M * M.subs(a, b) - M.subs(a, a + b)) == sp.zeros(2 * n, 2 * n)
                    checks += 1
    records.append("even_so2n_generators_ok")

    # 2. Odd cases m = 3, 5, 7 (n = 1, 2, 3): verify K_ij, F_ij, G_ij PLUS P_i(a), Q_i(a)
    for n in (1, 2, 3):
        m = 2 * n + 1
        S = S_mat(m)
        I = sp.eye(n)
        Z = sp.zeros(n, n)
        z_col = sp.zeros(n, 1)
        z_row = sp.zeros(1, n)
        for i in range(n):
            e_i = sp.zeros(n, 1)
            e_i[i, 0] = 1
            E_ii = sp.zeros(n, n)
            E_ii[i, i] = 1
            P = sp.BlockMatrix([
                [I, a * e_i, -(a**2 / sp.Integer(2)) * E_ii],
                [z_row, sp.Matrix([[1]]), -a * e_i.T],
                [Z, z_col, I],
            ]).as_explicit()
            Q = sp.BlockMatrix([
                [I, z_col, Z],
                [a * e_i.T, sp.Matrix([[1]]), z_row],
                [-(a**2 / sp.Integer(2)) * E_ii, -a * e_i, I],
            ]).as_explicit()
            for name, M in [("P", P), ("Q", Q)]:
                assert sp.simplify(M.T * S * M - S) == sp.zeros(m, m), (n, name)
                assert sp.simplify(M.det() - 1) == 0
                assert sp.simplify(M * M.subs(a, b) - M.subs(a, a + b)) == sp.zeros(m, m)
                assert sp.simplify(M.subs(a, 0) - sp.eye(m)) == sp.zeros(m, m)
                checks += 1
        if n >= 2:
            E_01 = sp.zeros(n, n)
            E_01[0, 1] = 1
            E_10 = sp.zeros(n, n)
            E_10[1, 0] = 1
            K_odd = sp.BlockMatrix([[I + a * E_01, z_col, Z], [z_row, sp.Matrix([[1]]), z_row], [Z, z_col, I - a * E_10]]).as_explicit()
            F_odd = sp.BlockMatrix([[I, z_col, Z], [z_row, sp.Matrix([[1]]), z_row], [a * (E_01 - E_10), z_col, I]]).as_explicit()
            G_odd = sp.BlockMatrix([[I, z_col, a * (E_01 - E_10)], [z_row, sp.Matrix([[1]]), z_row], [Z, z_col, I]]).as_explicit()
            for M in (K_odd, F_odd, G_odd):
                assert sp.simplify(M.T * S * M - S) == sp.zeros(m, m)
                assert sp.simplify(M.det() - 1) == 0
                checks += 1

    # 3. Essential m=2 exclusion check: SO_2(R, S_2) has only diag(u, u^{-1}) ~ R^*,
    # no off-diagonal unipotent factors preserve S_2 = [[0,1],[1,0]]!
    u, v = sp.symbols("u v")
    S2 = S_mat(2)
    # Any upper unitriangular [[1, a], [0, 1]] satisfies M^T S2 M = [[0,1],[1, 2a]] != S2 unless a=0!
    M2_up = sp.Matrix([[1, a], [0, 1]])
    assert sp.expand((M2_up.T * S2 * M2_up)[1, 1]) == 2 * a
    # And diagonal diag(u, u^{-1}) preserves S2 cleanly:
    D2 = sp.Matrix([[u, 0], [0, 1 / u]])
    assert sp.simplify(D2.T * S2 * D2 - S2) == sp.zeros(2, 2)
    checks += 2
    records.append("odd_so2n1_and_m2_obstruction_ok")

    cert_sha = hashlib.sha256("\n".join(records).encode()).hexdigest()
    print("PAPER=2611.27838")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
