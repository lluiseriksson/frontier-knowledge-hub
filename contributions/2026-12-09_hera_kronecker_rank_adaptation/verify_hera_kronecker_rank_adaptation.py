#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10249 (HERA: High Effective Rank
Adaptation via Kronecker-Structured Bases for Parameter-Efficient Fine-Tuning).
"""

import hashlib
import json
from fractions import Fraction


def mat_mul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][p] * B[p][j] for p in range(k)) for j in range(m)] for i in range(n)]


def mat_T(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = []
    for ia in range(ra):
        for ib in range(rb):
            row = []
            for ja in range(ca):
                for jb in range(cb):
                    row.append(A[ia][ja] * B[ib][jb])
            out.append(row)
    return out


def eye(n):
    return [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]


def main() -> None:
    # 1. Exact Kronecker orthonormal identity R^T R = (R_1^T R_1) x (R_2^T R_2) = I_{d1*d2}
    #    Use exact rational Cayley/Pythagorean orthonormal matrices (3/5, 4/5) and (5/13, 12/13)
    R1 = [
        [Fraction(3, 5), Fraction(-4, 5)],
        [Fraction(4, 5), Fraction(3, 5)],
    ]
    R2 = [
        [Fraction(5, 13), Fraction(-12, 13)],
        [Fraction(12, 13), Fraction(5, 13)],
    ]
    assert mat_mul(mat_T(R1), R1) == eye(2)
    assert mat_mul(mat_T(R2), R2) == eye(2)
    R = kron(R1, R2)
    assert len(R) == 4 and len(R[0]) == 4
    RtR_direct = mat_mul(mat_T(R), R)
    RtR_mixed = kron(mat_mul(mat_T(R1), R1), mat_mul(mat_T(R2), R2))
    assert RtR_direct == eye(4)
    assert RtR_mixed == eye(4)

    # 2. Exact mixed-product theorem for arbitrary A, B, C, D: (A x B)(C x D) = (AC) x (BD)
    A = [[Fraction(1, 2), Fraction(-3, 4)], [Fraction(2, 5), Fraction(1, 3)]]
    B = [[Fraction(5, 6), Fraction(1, 2)], [Fraction(-1, 4), Fraction(2, 3)]]
    C = [[Fraction(-2, 3), Fraction(1, 5)], [Fraction(3, 4), Fraction(-1, 2)]]
    D = [[Fraction(1, 3), Fraction(-1, 4)], [Fraction(2, 5), Fraction(3, 2)]]
    lhs = mat_mul(kron(A, B), kron(C, D))
    rhs = kron(mat_mul(A, C), mat_mul(B, D))
    assert lhs == rhs
    # Also trace multiplicativity: Tr(A x B) = Tr(A) * Tr(B)
    ab = kron(A, B)
    tr_kron = sum(ab[i][i] for i in range(4))
    tr_prod = sum(A[i][i] for i in range(2)) * sum(B[i][i] for i in range(2))
    assert tr_kron == tr_prod

    # 3. Exact Frobenius norm preservation under orthonormal Kronecker conjugation & parameter compression
    W = [[Fraction(3), Fraction(-1), Fraction(2), Fraction(0)],
         [Fraction(1), Fraction(4), Fraction(-2), Fraction(5)],
         [Fraction(-2), Fraction(0), Fraction(1), Fraction(3)],
         [Fraction(4), Fraction(-3), Fraction(2), Fraction(-1)]]
    RW = mat_mul(R, W)
    frob_W = sum(x ** 2 for row in W for x in row)
    frob_RW = sum(x ** 2 for row in RW for x in row)
    assert frob_W == frob_RW == 104
    # Parameter count saving (d1*d2)^2 - (d1^2 + d2^2) for d1=64, d2=64
    d1, d2 = 64, 64
    full_orth_params = (d1 * d2) ** 2
    kron_orth_params = d1 ** 2 + d2 ** 2
    assert full_orth_params - kron_orth_params == 16769024 > 0

    cert = {
        "arxiv": "2612.10249",
        "trace_kron": str(tr_kron),
        "frob_W": str(frob_W),
        "param_saving_64": full_orth_params - kron_orth_params,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
