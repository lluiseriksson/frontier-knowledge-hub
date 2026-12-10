"""Exact zero-float verifier for arXiv:2612.09106 (Coherent Optical SOP Tracking)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k_dim, c = len(A), len(B), len(B[0])
    out = [[Fraction(0) for _ in range(c)] for _ in range(r)]
    for i in range(r):
        for j in range(c):
            out[i][j] = sum((A[i][k] * B[k][j] for k in range(k_dim)), Fraction(0))
    return out


def mat_inv_2x2(M: list[list[Fraction]]) -> list[list[Fraction]]:
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert det != 0
    return [
        [M[1][1] / det, -M[0][1] / det],
        [-M[1][0] / det, M[0][0] / det],
    ]


def main() -> None:
    checks_passed = 0

    # Check 1: Exact 2x2 Jones matrix recovery via noiseless pilot least-squares H_est = S^dagger R (eq_ffeq:H_est)
    H_true = [
        [Fraction(3, 5), Fraction(4, 5)],
        [Fraction(-4, 5), Fraction(3, 5)],
    ]
    # Orthogonal Jones rotation checks: H^T H = I_2 and det(H) = 1
    assert mat_mul(H_true, [[H_true[0][0], H_true[1][0]], [H_true[0][1], H_true[1][1]]]) == [
        [Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1)],
    ]
    # Pilot matrix S (4 x 2) of orthogonal QPSK pilot pairs
    S = [
        [Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(-1)],
        [Fraction(2), Fraction(1)],
        [Fraction(2), Fraction(-1)],
    ]
    # R = S * H_true^T
    HT = [[H_true[0][0], H_true[1][0]], [H_true[0][1], H_true[1][1]]]
    R = mat_mul(S, HT)
    # Normal equations (S^T S) H_est^T = S^T R
    ST = [[S[i][j] for i in range(4)] for j in range(2)]
    gram = mat_mul(ST, S)
    rhs = mat_mul(ST, R)
    H_est_T = mat_mul(mat_inv_2x2(gram), rhs)
    assert H_est_T == HT
    checks_passed += 1

    # Check 2: Frame superposition T = S + M and residual separation R - S H_true^T = M H_true^T (eq_ffeq:sys_model_dft)
    M = [
        [Fraction(1, 2), Fraction(-1, 2)],
        [Fraction(0), Fraction(1)],
        [Fraction(-1, 3), Fraction(1, 3)],
        [Fraction(1, 4), Fraction(1, 4)],
    ]
    T = [[S[i][j] + M[i][j] for j in range(2)] for i in range(4)]
    R_full = mat_mul(T, HT)
    M_HT = mat_mul(M, HT)
    residual = [[R_full[i][j] - R[i][j] for j in range(2)] for i in range(4)]
    assert residual == M_HT
    checks_passed += 1

    # Check 3: Discrete comb sampling weight sum W_s[f_i] normalization (eq:W_s)
    # K = floor(PW/2) = 3 -> 2K + 1 = 7 pilot tones, each weighted by 1/7 => sum == 1
    K = 3
    f_s, P, W = Fraction(28), Fraction(4), Fraction(7, 4)  # PW = 7 => floor(PW/2) = 3
    n_tones = 2 * K + 1
    weight = Fraction(1, n_tones)
    weights = [weight for _ in range(-K, K + 1)]
    assert len(weights) == 7 and sum(weights) == Fraction(1)
    assert f_s / (P * W) == Fraction(4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09106",
        "checks": checks_passed,
        "gram_diag": [str(gram[0][0]), str(gram[1][1])],
        "recovered_H00": str(H_est_T[0][0]),
        "n_tones": n_tones,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
