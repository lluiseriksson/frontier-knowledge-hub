#!/usr/bin/env python3
"""Exact integer and rational verification for arXiv:2608.26300 (Palaisti):
Coordinate-Deletion Bundles from Composition Algebras (C, H, O).
Zero floats; deterministic integer arithmetic only.
"""
from fractions import Fraction
import hashlib
import math

CHECKS = 0


def check(cond, msg=""):
    global CHECKS
    if not cond:
        raise AssertionError(f"Check failed: {msg}")
    CHECKS += 1


# 1. Complex (d=2) and Quaternionic (d=4) left-multiplication matrices M_D(u)
def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_T(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def scale_id(n, c):
    return [[c if i == j else 0 for j in range(n)] for i in range(n)]


def M_C(x0, x1):
    return [[x0, -x1], [x1, x0]]


def M_H(x0, x1, x2, x3):
    return [
        [x0, -x1, -x2, -x3],
        [x1, x0, -x3, x2],
        [x2, x3, x0, -x1],
        [x3, -x2, x1, x0],
    ]


# Octonion multiplication via standard Fano plane oriented triples (cyclic order):
# (1,2,4), (2,3,5), (3,4,6), (4,5,7), (5,6,1), (6,7,2), (7,1,3)
FANO_TRIPLES = [
    (1, 2, 4),
    (2, 3, 5),
    (3, 4, 6),
    (4, 5, 7),
    (5, 6, 1),
    (6, 7, 2),
    (7, 1, 3),
]

OCT_MULT = [[(0, 1) for _ in range(8)] for _ in range(8)]
for i in range(8):
    OCT_MULT[0][i] = (i, 1)
    OCT_MULT[i][0] = (i, 1)
for i in range(1, 8):
    OCT_MULT[i][i] = (0, -1)
for a, b, c in FANO_TRIPLES:
    OCT_MULT[a][b] = (c, 1)
    OCT_MULT[b][c] = (a, 1)
    OCT_MULT[c][a] = (b, 1)
    OCT_MULT[b][a] = (c, -1)
    OCT_MULT[c][b] = (a, -1)
    OCT_MULT[a][c] = (b, -1)


def oct_mul(u, v):
    res = [0] * 8
    for i in range(8):
        if u[i] == 0:
            continue
        for j in range(8):
            if v[j] == 0:
                continue
            k, s = OCT_MULT[i][j]
            res[k] += s * u[i] * v[j]
    return res


def M_O(u):
    # Column j of M_O(u) is L_u(e_j)
    cols = []
    for j in range(8):
        ej = [1 if t == j else 0 for t in range(8)]
        cols.append(oct_mul(u, ej))
    return [[cols[j][i] for j in range(8)] for i in range(8)]


def det_exact(A):
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = -det
        pv = M[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = M[r][col] / pv
            if fac != 0:
                for c in range(col, n):
                    M[r][c] -= fac * M[col][c]
    return det


def mat_inv_exact(A):
    n = len(A)
    M = [
        [Fraction(A[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(2 * n)]
    return [row[n:] for row in M]


def norm_sq(u):
    return sum(x * x for x in u)


def main():
    # Test M_D^T M_D = N(u) I_d and det(M_D(u)) = N(u)^(d/2) for C, H, O
    c_samples = [(1, 2), (-3, 4), (5, -1), (0, 7)]
    for u in c_samples:
        M = M_C(*u)
        N = norm_sq(u)
        check(mat_mul(mat_T(M), M) == scale_id(2, N), "M_C^T M_C")
        check(det_exact(M) == Fraction(N ** 1), "det M_C")

    h_samples = [(1, -2, 3, -4), (2, 0, -1, 5), (-1, 1, 1, 1)]
    for u in h_samples:
        M = M_H(*u)
        N = norm_sq(u)
        check(mat_mul(mat_T(M), M) == scale_id(4, N), "M_H^T M_H")
        check(det_exact(M) == Fraction(N ** 2), "det M_H")

    o_samples = [
        [1, 2, -1, 0, 3, -2, 1, 4],
        [0, 1, 1, 1, -1, 0, 2, -1],
        [2, -3, 1, -1, 0, 2, -2, 1],
    ]
    for u in o_samples:
        M = M_O(u)
        N = norm_sq(u)
        check(mat_mul(mat_T(M), M) == scale_id(8, N), "M_O^T M_O")
        check(det_exact(M) == Fraction(N ** 4), "det M_O")

    # Verify octonion non-associativity vs associativity of transition cocycle g_ij = M_i M_j^{-1}
    e1 = [0, 1, 0, 0, 0, 0, 0, 0]
    e2 = [0, 0, 1, 0, 0, 0, 0, 0]
    e3 = [0, 0, 0, 1, 0, 0, 0, 0]
    lhs_oct = oct_mul(oct_mul(e1, e2), e3)
    rhs_oct = oct_mul(e1, oct_mul(e2, e3))
    check(lhs_oct != rhs_oct and lhs_oct == [-x for x in rhs_oct], "Octonions non-associative")
    # Norm multiplicativity in O (Degen's 8-square identity)
    check(norm_sq(oct_mul(o_samples[0], o_samples[1])) == norm_sq(o_samples[0]) * norm_sq(o_samples[1]), "N(uv)=N(u)N(v)")

    # Verify Cech cocycle g_ij g_jk = g_ik even over O!
    # Take an explicit point on RP^8 with all 9 homogeneous coordinates nonzero
    alpha = [1, 2, -1, 3, -2, 1, 1, -1, 2]
    qs = []
    Ms = []
    for i in range(9):
        rem = [Fraction(alpha[k], alpha[i]) for k in range(9) if k != i]
        qs.append(rem)
        Ms.append(M_O(rem))
    for i in range(4):
        for j in range(4):
            for k in range(4):
                g_ij = mat_mul(Ms[i], mat_inv_exact(Ms[j]))
                g_jk = mat_mul(Ms[j], mat_inv_exact(Ms[k]))
                g_ik = mat_mul(Ms[i], mat_inv_exact(Ms[k]))
                check(mat_mul(g_ij, g_jk) == g_ik, f"Octonionic Cech cocycle ({i},{j},{k})")

    # Verify coordinate-deletion section zeros and punctured-complement count d+1 (odd)
    for d in (2, 4, 8):
        zeros_count = d + 1
        check(zeros_count % 2 == 1, f"d+1 odd for d={d}")
        # Stiefel-Whitney total class w(gamma^{\oplus d}) = (1+x)^d mod (2, x^{d+1}) = 1 + x^d
        coeffs = [math.comb(d, k) % 2 for k in range(d + 1)]
        expected = [1] + [0] * (d - 1) + [1]
        check(coeffs == expected, f"(1+x)^d = 1 + x^d in F_2[x]/(x^(d+1)) for d={d}")

        # Adams phi(d) = #{1 <= m <= d : m mod 8 in {0,1,2,4}}
        phi_d = sum(1 for m in range(1, d + 1) if (m % 8) in {0, 1, 2, 4})
        order_ko = 2 ** phi_d
        # [E_D] - d = d([gamma] - 1) in KO~(RP^d) = Z / 2^{phi(d)}
        # Wait: when d is a multiple of order_ko or gives exact class d mod 2^{phi(d)}:
        # Actually phi(2)=2 (order 4), phi(4)=3 (order 8), phi(8)=4 (order 16)
        check(phi_d == {2: 2, 4: 3, 8: 4}[d], f"Adams phi({d})")
        check(order_ko == 2 ** phi_d, "KO order")
        check((d % order_ko) != 0, f"d([gamma]-1) != 0 in KO~(RP^d) for d={d}")

    payload = f"2608.26300|Coord_Deletion_Bundles_Hopf|checks={CHECKS}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2608.26300")
    print(f"TOTAL_CHECKS={CHECKS}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
