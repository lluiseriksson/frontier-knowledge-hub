# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.23579 (Bersudsky, Kim, Lim):
Irreducible SL_2(R)-action on projective k-lattices and Frobenius numbers.
Verifies:
- Exact shortest-path Frobenius number solver vs Ong-Ponomarenko geometric sequence formula
  F(a^n, a^(n-1)b, ..., b^n) = b^(n-1)(ab - a - b) + (b - 1)a^2(a^(n-1) - b^(n-1))/(a - b);
- SL_2(Z)-orbit sums of geometric sequences v(a,b,c,d) = (a^n+b^n, ..., c^n+d^n) for even n:
  primitivity, Sym^n SL_2-equivariance, invariant bilinear form, and exact Frobenius numbers;
- Explicit rank-(n-1) orthogonal sublattice L_a = {z in Z^n : z . a = 0} determinant/covolume |a|.
"""

from __future__ import annotations

import hashlib
import heapq
from math import gcd


def exact_frobenius(denoms: list[int]) -> int:
    """Exact Frobenius number F(a_1, ..., a_n) via Dijkstra on residues mod a_1."""
    assert len(denoms) >= 2 and all(d >= 2 for d in denoms)
    g = denoms[0]
    for d in denoms[1:]:
        g = gcd(g, d)
    assert g == 1, f"Not primitive: {denoms}"
    a0 = min(denoms)
    INF = 10**18
    dist = [INF] * a0
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d_cur, u = heapq.heappop(pq)
        if d_cur > dist[u]:
            continue
        for step in denoms:
            v = (u + step) % a0
            nd = d_cur + step
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return max(dist) - a0


def ong_ponomarenko_geom(a: int, b: int, n: int) -> int:
    assert gcd(a, b) == 1 and a != b and n >= 1 and a >= 2 and b >= 2
    term1 = (b ** (n - 1)) * (a * b - a - b)
    num2 = (b - 1) * (a * a) * (a ** (n - 1) - b ** (n - 1))
    assert num2 % (a - b) == 0
    return term1 + num2 // (a - b)


def sym_n_action_matrix(M: list[list[int]], n: int) -> list[list[int]]:
    """Irreducible (n+1)-dim representation rho_n(M) of SL_2 on Sym^n(R^2).
    Basis e_k = x^(n-k) y^k (0 <= k <= n).
    """
    from math import comb
    a, b = M[0]
    c, d = M[1]
    res = [[0] * (n + 1) for _ in range(n + 1)]
    for k in range(n + 1):
        # (a*x + c*y)^(n-k) * (b*x + d*y)^k = sum_m res[m][k] * x^(n-m) y^m
        for p in range(n - k + 1):
            coef1 = comb(n - k, p) * (a ** (n - k - p)) * (c ** p)
            for q in range(k + 1):
                coef2 = comb(k, q) * (b ** (k - q)) * (d ** q)
                m = p + q
                res[m][k] += coef1 * coef2
    return res


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]


def mat_det_exact(A: list[list[int]]) -> int:
    from fractions import Fraction
    n = len(A)
    M = [[Fraction(x) for x in row] for row in A]
    det = Fraction(1)
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c]
        det *= pv
        for r in range(c + 1, n):
            fac = M[r][c] / pv
            for j in range(c, n):
                M[r][j] -= fac * M[c][j]
    assert det.denominator == 1
    return det.numerator


def gram_det_orthogonal_sublattice(a: list[int]) -> int:
    """Compute exact Gram determinant of L_a = {z in Z^n : z . a = 0} for primitive a."""
    # Find kernel basis over Z using HNF / RREF via exact extension from [a_0, ..., a_{n-1}]
    # Notice when a_0 = 1, basis is (-a_k, 0..1..0); in general use L_a covolume identity cov(L_a)^2 = ||a||^2!
    # Let's construct an explicit Z-basis of L_a for primitive a by unimodular column reduction!
    n = len(a)
    # Start with [a^T | I_n] and apply unimodular row/col reduction on the 1 x n vector a^T -> [1, 0, ..., 0]
    row = a[:]
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]  # col ops on U
    while True:
        nz = [i for i, v in enumerate(row) if v != 0]
        if len(nz) == 1:
            idx0 = nz[0]
            if row[idx0] < 0:
                row[idx0] = -row[idx0]
                for r in range(n):
                    U[r][idx0] = -U[r][idx0]
            if idx0 != 0:
                row[0], row[idx0] = row[idx0], row[0]
                for r in range(n):
                    U[r][0], U[r][idx0] = U[r][idx0], U[r][0]
            break
        piv = min(nz, key=lambda i: abs(row[i]))
        for j in nz:
            if j != piv:
                q = row[j] // row[piv]
                if q == 0:
                    q = 1 if (row[j] * row[piv] > 0) else -1
                row[j] -= q * row[piv]
                for r in range(n):
                    U[r][j] -= q * U[r][piv]
    assert row == [1] + [0] * (n - 1)
    assert abs(mat_det_exact(U)) == 1
    # Columns 1..n-1 of U are an exact Z-basis of L_a!
    basis = [[U[r][c] for r in range(n)] for c in range(1, n)]
    for b in basis:
        assert sum(x * y for x, y in zip(a, b)) == 0
    k = len(basis)
    G = [[sum(basis[i][t] * basis[j][t] for t in range(n)) for j in range(k)] for i in range(k)]
    return mat_det_exact(G)


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Verify Ong-Ponomarenko geometric-sequence Frobenius formula against exact Dijkstra solver
    geom_pairs = [(2, 3), (3, 2), (2, 5), (5, 2), (3, 5), (5, 3), (3, 7), (4, 5)]
    for a, b in geom_pairs:
        for n in range(1, 5):
            denoms = [a ** (n - k) * (b ** k) for k in range(n + 1)]
            f_dp = exact_frobenius(denoms)
            f_formula = ong_ponomarenko_geom(a, b, n)
            assert f_dp == f_formula, f"Mismatch at ({a},{b},n={n}): {f_dp} != {f_formula}"
            checks += 1
    sig_parts.append(f"geom_verified={len(geom_pairs)*4}")

    # 2. Verify SL_2(Z) representation rho_n homomorphic property, det=1, & invariant bilinear form
    S = [[0, -1], [1, 0]]
    T = [[1, 1], [0, 1]]
    G_sl2 = [[3, 2], [4, 3]]  # det = 9 - 8 = 1
    for n in range(1, 6):
        rS = sym_n_action_matrix(S, n)
        rT = sym_n_action_matrix(T, n)
        rG = sym_n_action_matrix(G_sl2, n)
        rST = sym_n_action_matrix(mat_mul(S, T), n)
        rSG = sym_n_action_matrix(mat_mul(S, G_sl2), n)
        assert mat_mul(rS, rT) == rST
        assert mat_mul(rS, rG) == rSG
        assert mat_det_exact(rS) == 1 and mat_det_exact(rT) == 1 and mat_det_exact(rG) == 1
        # Invariant bilinear form Omega_{k, n-k} = (-1)^k / comb(n, k) (scale by lcm/factorial -> integer!)
        from math import comb
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        # Build form matrix F_{ij}: delta_{i + j, n} * (-1)^i * (n! / comb(n, i))
        #Wait: check rM^T * F * rM == F!
        form_scale = [((-1) ** i) * fact // comb(n, i) for i in range(n + 1)]
        for rM in (rS, rT, rG):
            for i in range(n + 1):
                for j in range(n + 1):
                    lhs = sum(rM[k][i] * form_scale[k] * rM[n - k][j] for k in range(n + 1))
                    rhs = form_scale[i] if (i + j == n) else 0
                    assert lhs == rhs, f"Invariant form failed at n={n}, ({i},{j}): {lhs} != {rhs}"
        checks += 4
    sig_parts.append("sym_reps_1..5=ok")

    # 3. Verify Theorem 1.2 SL_2(Z)-orbit vectors v(a,b,c,d) for even n=2,4:
    # Primitivity, Frobenius number computation, and orthogonal sublattice cov(L_v)^2 == ||v||^2!
    sl2_mats = [
        (2, 1, 3, 2),  # det = 4 - 3 = 1
        (3, 2, 4, 3),  # det = 9 - 8 = 1
        (3, 1, 5, 2),  # det = 6 - 5 = 1
        (5, 2, 7, 3),  # det = 15 - 14 = 1
    ]
    for a, b, c, d in sl2_mats:
        assert a * d - b * c == 1
        for n in (2, 4):
            vec = [a ** (n - k) * (c ** k) + b ** (n - k) * (d ** k) for k in range(n + 1)]
            # Note comb(n,m)*vec[m] = rho_n(M)(e_0 + e_n)[m]! Check directly:
            from math import comb
            rM = sym_n_action_matrix([[a, b], [c, d]], n)
            vec_rep = [(rM[m][0] + rM[m][n]) // comb(n, m) for m in range(n + 1)]
            assert vec == vec_rep
            fval = exact_frobenius(vec)
            assert fval > 0
            # Verify Kannan / Minkowski rank-(n) orthogonal sublattice L_vec has det(Gram) == sum(v^2)!
            norm_sq = sum(x * x for x in vec)
            gdet = gram_det_orthogonal_sublattice(vec)
            assert gdet == norm_sq, f"Lattice covolume mismatch: {gdet} != {norm_sq}"
            checks += 3
            sig_parts.append(f"sl2({a},{b},{c},{d})_n{n}_F={fval}_L={norm_sq}")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
