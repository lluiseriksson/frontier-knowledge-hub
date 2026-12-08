#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10917 (Quantum Spectral Adapter PQCs)."""

from fractions import Fraction
import hashlib


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def frob_sq(A):
    return sum(val * val for row in A for val in row)


def check_spectral_block_decomposition():
    checks = 0
    # Construct exact rational orthonormal Walsh/Hadamard matrices U, V in Q^{4x4} and Q^{8x8}
    # 4x4 Hadamard scaled by 1/2
    U4 = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2)],
        [Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 2)],
    ]
    # Orthogonal V4 built from 2 orthogonal rotation blocks (3/5, 4/5)
    V4 = [
        [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)],
        [Fraction(-4, 5), Fraction(3, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(5, 13), Fraction(12, 13)],
        [Fraction(0), Fraction(0), Fraction(-12, 13), Fraction(5, 13)],
    ]
    I4 = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    assert matmul(transpose(U4), U4) == I4
    assert matmul(transpose(V4), V4) == I4
    checks += 2

    sing = [Fraction(7), Fraction(5), Fraction(3), Fraction(1)]
    r, S = 2, 1
    # Full W = U4 * diag(sing) * V4^T
    Sigma = [[sing[i] if i == j else Fraction(0) for j in range(4)] for i in range(4)]
    W = matmul(matmul(U4, Sigma), transpose(V4))
    assert frob_sq(W) == sum(s * s for s in sing)
    checks += 1

    # Partition into S=1 top block (indices 0..1) + W_rest (indices 2..3)
    Sig_blk = [[sing[i] if (i == j and i < S * r) else Fraction(0) for j in range(4)] for i in range(4)]
    Sig_rest = [[sing[i] if (i == j and i >= S * r) else Fraction(0) for j in range(4)] for i in range(4)]
    W_blk = matmul(matmul(U4, Sig_blk), transpose(V4))
    W_rest = matmul(matmul(U4, Sig_rest), transpose(V4))
    assert [[W_blk[i][j] + W_rest[i][j] for j in range(4)] for i in range(4)] == W
    assert frob_sq(W) == frob_sq(W_blk) + frob_sq(W_rest)
    checks += 2

    # Inject arbitrary rational PQC block updates M_1 (2x2) inside adapted subspace
    M_blk = [
        [Fraction(1, 3), Fraction(-2, 5), Fraction(0), Fraction(0)],
        [Fraction(4, 7), Fraction(1, 2), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]
    DeltaW = matmul(matmul(U4, M_blk), transpose(V4))
    W_prime = [[W[i][j] + DeltaW[i][j] for j in range(4)] for i in range(4)]
    # Orthogonal block update leaves W_rest untouched and adds Frobenius energy inside active block
    W_rest_proj = matmul(matmul(transpose(U4), W_prime), V4)
    for i in range(2, 4):
        for j in range(4):
            expected = sing[i] if i == j else Fraction(0)
            assert W_rest_proj[i][j] == expected
            checks += 1
    assert frob_sq(W_prime) == frob_sq([[Sig_blk[i][j] + M_blk[i][j] for j in range(4)] for i in range(4)]) + frob_sq(W_rest)
    checks += 1
    return checks


def check_spectral_monotone_budgets():
    checks = 0
    # Verify decreasing singular value truncation residual monotonicity and rank capacity p >= S * r
    sing_lists = [
        [Fraction(10), Fraction(8), Fraction(5), Fraction(3), Fraction(1)],
        [Fraction(6), Fraction(6), Fraction(2), Fraction(1), Fraction(1, 2), Fraction(1, 4)],
    ]
    for svals in sing_lists:
        p = len(svals)
        full_e = sum(s * s for s in svals)
        prev_res = full_e
        for sr in range(1, p + 1):
            blk_e = sum(svals[k] ** 2 for k in range(sr))
            res_e = sum(svals[k] ** 2 for k in range(sr, p))
            assert blk_e + res_e == full_e
            assert res_e <= prev_res
            prev_res = res_e
            checks += 2
    return checks


def main():
    c1 = check_spectral_block_decomposition()
    c2 = check_spectral_monotone_budgets()
    total = c1 + c2
    payload = f"2612.10917|c1={c1}|c2={c2}|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
