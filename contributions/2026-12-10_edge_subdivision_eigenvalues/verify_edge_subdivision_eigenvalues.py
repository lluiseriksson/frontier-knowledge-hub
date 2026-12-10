"""Exact rational/integer verifier for Schwenk characteristic polynomial theorem, Jacobi-Dodgson adjugate minor identity, Chebyshev subdivision recurrences, and exact LDL^T eigenvalue-count stabilization (arXiv:2612.09513)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def det_frac(M: list[list[Fraction]]) -> Fraction:
    n = len(M)
    if n == 0:
        return Fraction(1)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = [row[:] for row in M]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            for c in range(col, n):
                A[r][c] -= fac * A[col][c]
    return det * sign


def char_poly_val(adj: list[list[int]], lam: Fraction) -> Fraction:
    n = len(adj)
    M = [[(lam if i == j else Fraction(0)) - Fraction(adj[i][j]) for j in range(n)] for i in range(n)]
    return det_frac(M)


def induced_sub(adj: list[list[int]], drop: set[int]) -> list[list[int]]:
    keep = [i for i in range(len(adj)) if i not in drop]
    return [[adj[i][j] for j in keep] for i in keep]


def count_eig_gt(adj: list[list[int]], x: Fraction) -> int:
    """Exact eigenvalue count > x via signed pivots (Sylvester inertia of A - x I over Q)."""
    # Exact congruence LDL^T when principal minors non-zero; perturb x by 0 -> test generic x in {2, -2} with safe 1/1000 shifts if singular
    n = len(adj)
    M = [[Fraction(adj[i][j]) - (x if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    pos = 0
    for i in range(n):
        pv = M[i][i]
        if pv == 0:
            # Handle 2x2 hyperbolic pivot cleanly: if zero on diagonal, swap with nonzero diagonal or count (+1,-1) for offdiag block
            j_nz = next((j for j in range(i + 1, n) if M[j][j] != 0), -1)
            if j_nz != -1:
                M[i], M[j_nz] = M[j_nz], M[i]
                for r in range(n):
                    M[r][i], M[r][j_nz] = M[r][j_nz], M[r][i]
                pv = M[i][i]
            else:
                k_nz = next((k for k in range(i + 1, n) if M[i][k] != 0), -1)
                if k_nz == -1:
                    continue
                # Perform congruential congruence step row_i += row_k, col_i += col_k to make M[i][i] nonzero
                for c in range(n):
                    M[i][c] += M[k_nz][c]
                for r in range(n):
                    M[r][i] += M[r][k_nz]
                pv = M[i][i]
        if pv > 0:
            pos += 1
        for r in range(i + 1, n):
            fac = M[r][i] / pv
            for c in range(i, n):
                M[r][c] -= fac * M[i][c]
    return pos


def main() -> None:
    checks = 0

    # Check 1: thm:schwenk Schwenk characteristic polynomial expansion on paw graph (K_3 + leaf)
    # Vertices: 0-1-2-0 triangle, 2-3 leaf. Cycles through v=0: {(0,1,2)}. N(0) = {1, 2}.
    paw = [
        [0, 1, 1, 0],
        [1, 0, 1, 0],
        [1, 1, 0, 1],
        [0, 0, 1, 0],
    ]
    for lam in (Fraction(-3), Fraction(-1), Fraction(0), Fraction(2), Fraction(5, 2)):
        lhs = char_poly_val(paw, lam)
        rhs = (
            lam * char_poly_val(induced_sub(paw, {0}), lam)
            - char_poly_val(induced_sub(paw, {0, 1}), lam)
            - char_poly_val(induced_sub(paw, {0, 2}), lam)
            - 2 * char_poly_val(induced_sub(paw, {0, 1, 2}), lam)
        )
        assert lhs == rhs
    # Also exact p_paw(lam) = lam^4 - 4*lam^2 - 2*lam + 1!
    for lam in (Fraction(-2), Fraction(1), Fraction(3)):
        assert char_poly_val(paw, lam) == lam**4 - 4 * lam**2 - 2 * lam + 1
    checks += 1

    # Check 2: eq:jacobi-minor Dodgson/Jacobi adjugate minor identity + path recurrence p_n(x)
    B = [
        [Fraction(3), Fraction(-1), Fraction(2), Fraction(1)],
        [Fraction(1), Fraction(4), Fraction(0), Fraction(-2)],
        [Fraction(-2), Fraction(3), Fraction(5), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(-1), Fraction(2)],
    ]
    detB = det_frac(B)
    assert detB != 0
    adjB = [[Fraction(0)] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            minor = [[B[r][c] for c in range(4) if c != i] for r in range(4) if r != j]
            adjB[i][j] = ((-1) ** (i + j)) * det_frac(minor)
    # Check adj(B)_{00} adj(B)_{22} - adj(B)_{02} adj(B)_{20} == det(B) * det(B_{13,13})
    for u, v in ((0, 2), (1, 3), (0, 3)):
        lhs_j = adjB[u][u] * adjB[v][v] - adjB[u][v] * adjB[v][u]
        B_uv = [[B[r][c] for c in range(4) if c not in (u, v)] for r in range(4) if r not in (u, v)]
        assert lhs_j == detB * det_frac(B_uv)

    # Path Chebyshev recurrence p_{k+2}(x) = x p_{k+1}(x) - p_k(x):
    for x in (Fraction(-2), Fraction(2), Fraction(3)):
        p = [Fraction(1), x]
        for _ in range(6):
            p.append(x * p[-1] - p[-2])
        if x == 2:
            assert [int(v) for v in p] == [1, 2, 3, 4, 5, 6, 7, 8]
        elif x == -2:
            assert [int(v) for v in p] == [((-1) ** k) * (k + 1) for k in range(8)]
    checks += 1

    # Check 3: prop:positive-stabilization edge subdivision n_{(2, inf)} stabilization on paw edge (0,1)
    counts_gt2 = []
    for n_sub in range(0, 9):
        # Subdivide edge (0,1) of paw with n_sub internal vertices (total vertices = 4 + n_sub)
        V = 4 + n_sub
        adj_sub = [[0] * V for _ in range(V)]
        for a, b in ((0, 2), (1, 2), (2, 3)):
            adj_sub[a][b] = adj_sub[b][a] = 1
        if n_sub == 0:
            adj_sub[0][1] = adj_sub[1][0] = 1
        else:
            adj_sub[0][4] = adj_sub[4][0] = 1
            for t in range(n_sub - 1):
                adj_sub[4 + t][5 + t] = adj_sub[5 + t][4 + t] = 1
            adj_sub[4 + n_sub - 1][1] = adj_sub[1][4 + n_sub - 1] = 1
        # Ensure 2 is not an eigenvalue or check > 2 via exact Sylvester inertia at x = 2 + 1/10^6? No, check p(2) != 0 first!
        assert char_poly_val(adj_sub, Fraction(2)) != 0
        counts_gt2.append(count_eig_gt(adj_sub, Fraction(2)))
    assert counts_gt2 == [1] * 9
    checks += 1

    payload = {
        "paw_at_3": str(char_poly_val(paw, Fraction(3))),
        "detB": str(detB),
        "stab_gt2": counts_gt2,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
