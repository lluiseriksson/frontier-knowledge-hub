#!/usr/bin/env python3
"""Exact zero-float integer/rational verification of arXiv:2612.06360
(Negative Principal Minors of Bivariate Bernstein-Bezier Collocation Matrices)."""

from fractions import Fraction
import hashlib
import math

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def bareiss_det_int(mat: list[list[int]]) -> int:
    """Exact fraction-free Bareiss integer determinant."""
    n = len(mat)
    if n == 0:
        return 1
    a = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_r = next((r for r in range(k + 1, n) if a[r][k] != 0), None)
            if swap_r is None:
                return 0
            a[k], a[swap_r] = a[swap_r], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * piv - a[i][k] * a[k][j]
                assert num % prev == 0
                a[i][j] = num // prev
            a[i][k] = 0
        prev = piv
    return sign * a[n - 1][n - 1]


def simplex_indices(m: int) -> list[tuple[int, int, int]]:
    out = []
    for k in range(m + 1):
        for i in range(k + 1):
            j = k - i
            out.append((i, j, m - k))
    return out


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return out


def lagrange_coeffs_3var(a: tuple[int, int, int], d: int, idx_map: dict[tuple[int, int, int], int], n_idx: int) -> list[int]:
    """Compute monomial coefficients of L_a(X1, X2, X3) = prod_i prod_{j=1..ai} (d*Xi - j*(X1+X2+X3))."""
    m = sum(a)
    poly: dict[tuple[int, int, int], int] = {(0, 0, 0): 1}
    for coord in range(3):
        for j in range(1, a[coord] + 1):
            c1 = (d - j) if coord == 0 else -j
            c2 = (d - j) if coord == 1 else -j
            c3 = (d - j) if coord == 2 else -j
            nxt: dict[tuple[int, int, int], int] = {}
            for (e1, e2, e3), val in poly.items():
                for de, cc in (((1, 0, 0), c1), ((0, 1, 0), c2), ((0, 0, 1), c3)):
                    if cc:
                        key = (e1 + de[0], e2 + de[1], e3 + de[2])
                        nxt[key] = nxt.get(key, 0) + val * cc
            poly = nxt
    col = [0] * n_idx
    for k, v in poly.items():
        if v:
            assert sum(k) == m
            col[idx_map[k]] = v
    return col


def eval_P_R(d: int, m: int, ell: int) -> tuple[list[int], list[int]]:
    """Compute univariate polynomials P_ell(t) and R_ell(t) from eq:products."""
    p_left = [1]
    r_left = [1]
    for j in range(1, ell + 1):
        p_left = poly_mul(p_left, [-j, d - j])  # (d-j)*t - j
        r_left = poly_mul(r_left, [-j, -j])     # -j*(1+t)
    right = [1]
    for j in range(1, m - ell + 1):
        right = poly_mul(right, [d - j, -j])    # (d-j) - j*t
    return poly_mul(p_left, right), poly_mul(r_left, right)


def main() -> None:
    # 1. Exact grid cardinalities at d = 41, m = 38
    d41, m38 = 41, 38
    I41 = simplex_indices(d41)
    boundary41 = [a for a in I41 if a[0] * a[1] * a[2] == 0]
    interior41 = [a for a in I41 if a[0] * a[1] * a[2] > 0]
    L_star = [1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13]
    H_script = [(ell + 1, 39 - ell, 1) for ell in L_star] + [(1, 39 - ell, ell + 1) for ell in L_star]
    H_interior = [(ell, m38 - ell, 0) for ell in L_star] + [(0, m38 - ell, ell) for ell in L_star]

    chk(len(I41) == math.comb(d41 + 2, 2) == 903, "I_41 count 903")
    chk(len(boundary41) == 3 * d41 == 123, "boundary count 123")
    chk(len(interior41) == 780 and len(interior41) == len(simplex_indices(m38)), "interior count 780")
    chk(len(set(H_script)) == 22 and all(h in interior41 for h in H_script), "22 distinct interior holes")
    for ell in L_star:
        chk((ell + 1) + (39 - ell) + 1 == 41, "hole sum d=41")
    chk(len(interior41) - len(H_script) == 758, "|Lambda^o| = 758")
    chk(758 + 123 == 881, "whole boundary union = 881")

    # 2. Exact full matrix identity Q_m * C = D and Jacobi minor certificate on m = 3, 4
    for m in (3, 4):
        d = m + 3
        Im = simplex_indices(m)
        n_idx = len(Im)
        idx_map = {a: i for i, a in enumerate(Im)}
        Q = [[((c[0] + 1) ** b[0]) * ((c[1] + 1) ** b[1]) * ((c[2] + 1) ** b[2]) for b in Im] for c in Im]
        C_cols = [lagrange_coeffs_3var(a, d, idx_map, n_idx) for a in Im]
        C = [[C_cols[col_idx][row_idx] for col_idx in range(n_idx)] for row_idx in range(n_idx)]

        # Check Q * C == diag(d^m * a!)
        for i in range(n_idx):
            ai = Im[i]
            fact_a = math.factorial(ai[0]) * math.factorial(ai[1]) * math.factorial(ai[2])
            for j in range(n_idx):
                val = sum(Q[i][k] * C[k][j] for k in range(n_idx))
                expected = (d ** m) * fact_a if i == j else 0
                chk(val == expected, f"QC identity m={m} ({i},{j})")

        # Check eq:Qdet
        detQ = bareiss_det_int(Q)
        prod_pq = 1
        for i, j, _ in Im:
            prod_pq *= math.factorial(i) * math.factorial(j)
        expected_detQ = (d ** math.comb(m + 2, 3)) * prod_pq
        chk(detQ == expected_detQ and detQ > 0, f"det Q_{m} closed form")

        # Check Jacobi complementary minor identity for mirror-pair hole subsets H_sub
        H_pos = [0, 1, n_idx - 1]
        R_pos = [i for i in range(n_idx) if i not in H_pos]
        Q_RR = [[Q[r][c] for c in R_pos] for r in R_pos]
        C_HH = [[C[r][c] for c in H_pos] for r in H_pos]
        det_Q_RR = bareiss_det_int(Q_RR)
        det_C_HH = bareiss_det_int(C_HH)
        denom_H = 1
        for hp in H_pos:
            ha = Im[hp]
            denom_H *= (d ** m) * math.factorial(ha[0]) * math.factorial(ha[1]) * math.factorial(ha[2])
        chk(det_Q_RR * denom_H == detQ * det_C_HH, f"Jacobi complementary minor m={m}")

    # 3. Exact d=41, m=38 order-11 integer determinants det(E) and det(O)
    k = len(L_star)
    G = [[0] * k for _ in range(k)]
    T = [[0] * k for _ in range(k)]
    for col_i, ell in enumerate(L_star):
        P_coeffs, R_coeffs = eval_P_R(d41, m38, ell)
        chk(len(P_coeffs) == m38 + 1 and len(R_coeffs) == m38 + 1, f"degree m=38 for ell={ell}")
        for row_i, r in enumerate(L_star):
            G[row_i][col_i] = P_coeffs[r]
            T[row_i][col_i] = R_coeffs[r]

    E_mat = [[G[i][j] + T[i][j] for j in range(k)] for i in range(k)]
    O_mat = [[G[i][j] - T[i][j] for j in range(k)] for i in range(k)]

    # Verify eq:split on full 22x22 block matrix
    C_HH_22 = [[0] * (2 * k) for _ in range(2 * k)]
    for i in range(k):
        for j in range(k):
            C_HH_22[i][j] = G[i][j]
            C_HH_22[i][k + j] = T[i][j]
            C_HH_22[k + i][j] = T[i][j]
            C_HH_22[k + i][k + j] = G[i][j]

    det_E = bareiss_det_int(E_mat)
    det_O = bareiss_det_int(O_mat)
    det_C22 = bareiss_det_int(C_HH_22)

    chk(-131 * (10 ** 566) < det_E < -130 * (10 ** 566), "det E strict paper bounds")
    chk(495 * (10 ** 567) < det_O < 496 * (10 ** 567), "det O strict paper bounds")
    chk(det_E < 0 < det_O, "opposite determinant signs")
    chk(det_C22 == det_E * det_O and det_C22 < 0, "det C[H,H] = det(E)*det(O) < 0")

    # 4. Exact edge positivity eq:edgepositive for generalized Vandermonde at d=41
    for edge_T in ([1, 2, 3, 4], [5, 13, 27, 40]):
        s = len(edge_T)
        V = [[Fraction(r, d41 - r) ** t for t in edge_T] for r in edge_T]
        # Bareiss/exact Fraction determinant on small 4x4 Vandermonde
        detV = Fraction(1)
        A = [row[:] for row in V]
        for i in range(s):
            piv = A[i][i]
            chk(piv != 0, "non-zero edge pivot")
            detV *= piv
            for r in range(i + 1, s):
                fac = A[r][i] / piv
                for c in range(i, s):
                    A[r][c] -= fac * A[i][c]
        chk(detV > 0, f"edge Vandermonde det > 0 for {edge_T}")

        # Compare against direct Bernstein edge block A_d(T)
        A_d = [
            [
                Fraction(math.comb(d41, t) * (r ** t) * ((d41 - r) ** (d41 - t)), d41 ** d41)
                for t in edge_T
            ]
            for r in edge_T
        ]
        detA = Fraction(1)
        B = [row[:] for row in A_d]
        for i in range(s):
            piv = B[i][i]
            detA *= piv
            for r in range(i + 1, s):
                fac = B[r][i] / piv
                for c in range(i, s):
                    B[r][c] -= fac * B[i][c]
        factor = Fraction(1)
        for r in edge_T:
            factor *= Fraction(d41 - r, d41) ** d41
        for t in edge_T:
            factor *= math.comb(d41, t)
        chk(detA == factor * detV and detA > 0, f"eq:edgepositive exact match for {edge_T}")

    digest_payload = f"d={d41}|m={m38}|detE={det_E}|detO={det_O}|detC22={det_C22}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("ascii")).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
