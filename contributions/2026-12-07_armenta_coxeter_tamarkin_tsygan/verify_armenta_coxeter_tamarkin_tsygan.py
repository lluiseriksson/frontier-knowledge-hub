#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for arXiv:2606.15595 (Marco Armenta,
The Coxeter transformation as an automorphism of the Tamarkin-Tsygan calculus)."""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n, m, p = len(a), len(b), len(b[0])
    return [
        [sum((a[i][k] * b[k][j] for k in range(m)), Fraction(0)) for j in range(p)]
        for i in range(n)
    ]


def mat_add(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(a: list[list[Fraction]], c: Fraction) -> list[list[Fraction]]:
    return [[c * x for x in row] for row in a]


def mat_T(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def mat_eye(n: int) -> list[list[Fraction]]:
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def mat_pow(a: list[list[Fraction]], k: int) -> list[list[Fraction]]:
    res = mat_eye(len(a))
    for _ in range(k):
        res = mat_mul(res, a)
    return res


def mat_trace(a: list[list[Fraction]]) -> Fraction:
    return sum((a[i][i] for i in range(len(a))), Fraction(0))


def mat_det(a: list[list[Fraction]]) -> Fraction:
    n = len(a)
    m = [list(row) for row in a]
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        pv = m[col][col]
        det *= pv
        for r in range(col + 1, n):
            factor = m[r][col] / pv
            for c in range(col, n):
                m[r][c] -= factor * m[col][c]
    return det


def mat_inv(a: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    aug = [list(a[i]) + list(mat_eye(n)[i]) for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            raise ZeroDivisionError("Singular matrix")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][c] - f * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def mat_rank(a: list[list[Fraction]]) -> int:
    n = len(a)
    m_cols = len(a[0])
    m = [list(row) for row in a]
    rk = 0
    for col in range(m_cols):
        piv = next((r for r in range(rk, n) if m[r][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][col]
        for r in range(rk + 1, n):
            f = m[r][col] / pv
            for c in range(col, m_cols):
                m[r][c] -= f * m[rk][c]
        rk += 1
    return rk


def charpoly(a: list[list[Fraction]]) -> list[int]:
    """Return [c_0, c_1, ..., c_n] for det(xI - a) = sum c_k x^k using Faddeev-LeVerrier."""
    n = len(a)
    B = mat_eye(n)
    coeffs = [Fraction(1)]  # leading c_n = 1
    for k in range(1, n + 1):
        AB = mat_mul(a, B)
        c = -mat_trace(AB) / Fraction(k)
        coeffs.append(c)
        B = mat_add(AB, mat_scale(mat_eye(n), c))
    assert all(all(x == 0 for x in row) for row in B)
    out = []
    for c in reversed(coeffs):
        assert c.denominator == 1
        out.append(c.numerator)
    return out


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_pow(p: list[int], k: int) -> list[int]:
    res = [1]
    for _ in range(k):
        res = poly_mul(res, p)
    return res


def cartan_from_dag(n: int, edges: list[tuple[int, int]]) -> list[list[Fraction]]:
    """Compute Cartan matrix C_ij = dim e_j A e_i = #paths from i to j in a DAG quiver."""
    adj = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for u, v in edges:
        adj[u][v] += Fraction(1)
    C = mat_eye(n)
    cur = adj
    for _ in range(n):
        C = mat_add(C, cur)
        cur = mat_mul(cur, adj)
    assert all(all(x == 0 for x in row) for row in cur)
    return C


def coxeter_matrix(C: list[list[Fraction]]) -> list[list[Fraction]]:
    """Lemma lem:coxmatrix: Phi_A = - C_A^{-1} C_A^T."""
    return mat_scale(mat_mul(mat_inv(C), mat_T(C)), Fraction(-1))


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - i + 1
        den *= i
    return num // den


def main() -> None:
    checks = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(msg)
        checks += 1

    # 1. Lemma lem:coxmatrix on D4 and A4 (Example cor:example)
    # Q_A (D4): 2->1, 3->1, 4->1; vertices 1,2,3,4 -> indices 0,1,2,3
    C_D4 = cartan_from_dag(4, [(1, 0), (2, 0), (3, 0)])
    # Compare with display in lines 1017-1020 of tex
    chk(
        C_D4
        == [
            [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
            [Fraction(1), Fraction(0), Fraction(1), Fraction(0)],
            [Fraction(1), Fraction(0), Fraction(0), Fraction(1)],
        ],
        "C_D4 mismatch",
    )
    C_A4 = cartan_from_dag(4, [(0, 1), (1, 2), (2, 3)])
    chk(
        C_A4
        == [
            [Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
            [Fraction(0), Fraction(1), Fraction(1), Fraction(1)],
            [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        ],
        "C_A4 mismatch",
    )

    chk(mat_det(C_D4) == 1, "det C_D4")
    chk(mat_det(C_A4) == 1, "det C_A4")
    Phi_D4 = coxeter_matrix(C_D4)
    Phi_A4 = coxeter_matrix(C_A4)

    # Check C * Phi + C^T = 0
    chk(mat_add(mat_mul(C_D4, Phi_D4), mat_T(C_D4)) == [[Fraction(0)] * 4 for _ in range(4)], "D4 cox eq")
    chk(mat_add(mat_mul(C_A4, Phi_A4), mat_T(C_A4)) == [[Fraction(0)] * 4 for _ in range(4)], "A4 cox eq")

    # Coxeter polynomials: D4 -> 1 + x + 0 x^2 + x^3 + x^4 = (x+1)^2 (x^2-x+1), A4 -> 1 + x + x^2 + x^3 + x^4
    phi_D4 = charpoly(Phi_D4)
    phi_A4 = charpoly(Phi_A4)
    chk(phi_D4 == [1, 1, 0, 1, 1], f"phi_D4={phi_D4}")
    chk(phi_D4 == poly_mul(poly_pow([1, 1], 2), [1, -1, 1]), "D4 factored")
    chk(phi_A4 == [1, 1, 1, 1, 1], f"phi_A4={phi_A4}")
    chk([phi_A4[i] - phi_D4[i] for i in range(5)] == [0, 0, 1, 0, 0], "phi_B - phi_A = x^2")

    # Coxeter numbers h(D4) = 6, h(A4) = 5
    chk(mat_pow(Phi_D4, 6) == mat_eye(4) and mat_pow(Phi_D4, 3) != mat_eye(4) and mat_pow(Phi_D4, 2) != mat_eye(4), "D4 order 6")
    chk(mat_pow(Phi_A4, 5) == mat_eye(4) and mat_pow(Phi_A4, 1) != mat_eye(4), "A4 order 5")

    # Congruence invariance C -> P C P^T (det P = +-1) and C -> C^T (Lemma lem:coxmatrix)
    P = [
        [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    ]
    chk(mat_det(P) == 1, "P unimodular")
    C_D4_cong = mat_mul(mat_mul(P, C_D4), mat_T(P))
    chk(charpoly(coxeter_matrix(C_D4_cong)) == phi_D4, "P C P^T invariance")
    chk(charpoly(coxeter_matrix(mat_T(C_D4))) == phi_D4, "C^T invariance")
    chk(charpoly(coxeter_matrix(mat_T(C_A4))) == phi_A4, "A4 C^T invariance")

    # 2. Example ex:notcomplete: smallest cospectral trees T (spider) & T' (double star) on 8 vertices
    # Q_T: 1->2, 1->3, 1->4, 1->5, 1->6->7->8 (indices 0..7)
    edges_T = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (5, 6), (6, 7)]
    # Q_T': 1->2, 1->3, 1->4, 1->5, 2->6, 2->7, 2->8
    edges_Tp = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7)]
    C_T = cartan_from_dag(8, edges_T)
    C_Tp = cartan_from_dag(8, edges_Tp)
    Phi_T = coxeter_matrix(C_T)
    Phi_Tp = coxeter_matrix(C_Tp)
    phi_T = charpoly(Phi_T)
    phi_Tp = charpoly(Phi_Tp)
    expected_T_poly = poly_mul(poly_pow([1, 1], 4), [1, -3, 1, -3, 1])
    chk(phi_T == expected_T_poly, f"phi_T={phi_T} vs {expected_T_poly}")
    chk(phi_Tp == expected_T_poly, f"phi_Tp={phi_Tp}")
    # Also test an orientation flip on T' matching quiver drawing in lines 1114-1122:
    # 3->1, 4->1, 5->1, 1->2, 2->6, 2->7, 2->8
    edges_Tp_drawn = [(2, 0), (3, 0), (4, 0), (0, 1), (1, 5), (1, 6), (1, 7)]
    Phi_Tp_drawn = coxeter_matrix(cartan_from_dag(8, edges_Tp_drawn))
    chk(charpoly(Phi_Tp_drawn) == expected_T_poly, "orientation invariance T'")
    # Semisimplicity at -1: rank(Phi + I) == 4
    chk(mat_rank(mat_add(Phi_T, mat_eye(8))) == 4, "rank(Phi_T + I) == 4")
    chk(mat_rank(mat_add(Phi_Tp, mat_eye(8))) == 4, "rank(Phi_Tp + I) == 4")
    chk(mat_rank(mat_add(Phi_Tp_drawn, mat_eye(8))) == 4, "rank(Phi_Tp_drawn + I) == 4")
    # Distinct degree sequences: (5,2,2,1,1,1,1,1) vs (4,4,1,1,1,1,1,1)
    def deg_seq(n: int, es: list[tuple[int, int]]) -> list[int]:
        d = [0] * n
        for u, v in es:
            d[u] += 1
            d[v] += 1
        return sorted(d, reverse=True)

    chk(deg_seq(8, edges_T) == [5, 2, 2, 1, 1, 1, 1, 1], "T deg_seq")
    chk(deg_seq(8, edges_Tp_drawn) == [4, 4, 1, 1, 1, 1, 1, 1], "T' deg_seq")

    # 3. Example ex:projspace & Remark rem:gldim: Beilinson algebra B_n of P^n (n=1,2,3,4)
    # Cartan matrix (C_{B_n})_{i,j} = comb(n + j - i, n) for 0 <= i <= j <= n else 0
    for n in range(1, 5):
        C_Bn = [
            [Fraction(comb(n + j - i, n) if i <= j else 0) for j in range(n + 1)]
            for i in range(n + 1)
        ]
        chk(mat_det(C_Bn) == 1, f"det C_B{n}")
        Phi_Bn = coxeter_matrix(C_Bn)
        poly_Bn = charpoly(Phi_Bn)
        expected_Bn = poly_pow([(-1) ** n, 1], n + 1)
        chk(poly_Bn == expected_Bn, f"phi_B{n}={poly_Bn} vs {expected_Bn}")
        # Single Jordan block with eigenvalue (-1)^(n+1): (Phi_Bn - (-1)^(n+1) I)^n != 0, ^{n+1} == 0
        eig = Fraction((-1) ** (n + 1))
        N_Bn = mat_add(Phi_Bn, mat_scale(mat_eye(n + 1), -eig))
        chk(mat_pow(N_Bn, n) != [[Fraction(0)] * (n + 1) for _ in range(n + 1)], f"B{n} rank n nilp")
        chk(mat_pow(N_Bn, n + 1) == [[Fraction(0)] * (n + 1) for _ in range(n + 1)], f"B{n} (Phi - eig I)^(n+1)=0")
        chk(mat_trace(Phi_Bn) == Fraction((n + 1) * ((-1) ** (n + 1))), f"tr Phi_B{n}")
        # Check Happel trace bound for even n >= 2: -tr(Phi_{B_n}) = n + 1 > 1 -> non-hereditary!
        if n == 2:
            chk(-mat_trace(Phi_Bn) == 3 and -mat_trace(Phi_Bn) > 1, "B_2 Happel obstruction tr=-3")

    # 4. Corollary cor:happel power trace identity on A4 and B2: tr(Phi^m) verified
    for m in range(1, 7):
        chk(mat_trace(mat_pow(Phi_D4, m)).denominator == 1, f"D4 tr Phi^{m} int")
    chk(mat_trace(Phi_D4) == -1 and mat_trace(mat_pow(Phi_D4, 2)) == 1 and mat_trace(mat_pow(Phi_D4, 3)) == -4, "D4 Newton power traces")
    chk(mat_trace(Phi_A4) == -1 and mat_trace(mat_pow(Phi_A4, 2)) == -1 and mat_trace(mat_pow(Phi_A4, 3)) == -1, "A4 Newton power traces")

    cert = {
        "arxiv_id": "2606.15595",
        "phi_D4": phi_D4,
        "phi_A4": phi_A4,
        "phi_T": phi_T,
        "phi_Tp": phi_Tp,
        "B2_tr": int(mat_trace(coxeter_matrix([[Fraction(comb(2 + j - i, 2) if i <= j else 0) for j in range(3)] for i in range(3)]))),
        "checks_passed": checks,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
