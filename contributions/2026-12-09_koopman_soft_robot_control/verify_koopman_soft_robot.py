#!/usr/bin/env python3
"""Exact verifier for Learned Koopman Controllers for Pneumatic Soft Robots (arXiv:2612.09952)."""
from fractions import Fraction
import hashlib
import json


def mat_mul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def check_koopman_lifted_rollout_linearity():
    # Eq (eq:koopman-model): z_{k+1} = A z_k + B u_k
    # Exact superposition & Duhamel formula:
    # z_3 = A^3 z_0 + A^2 B u_0 + A B u_1 + B u_2!
    A = [[Fraction(1, 2), Fraction(1, 4)], [Fraction(0), Fraction(1, 3)]]
    B = [[Fraction(1)], [Fraction(2)]]
    z0 = [Fraction(2), Fraction(-3)]
    us = [[Fraction(1)], [Fraction(-1, 2)], [Fraction(3, 4)]]

    z = list(z0)
    for u in us:
        Az = mat_vec(A, z)
        Bu = mat_vec(B, u)
        z = [a + b for a, b in zip(Az, Bu)]

    # Direct Duhamel closed form
    A2 = mat_mul(A, A)
    A3 = mat_mul(A2, A)
    t0 = mat_vec(A3, z0)
    t1 = mat_vec(A2, mat_vec(B, us[0]))
    t2 = mat_vec(A, mat_vec(B, us[1]))
    t3 = mat_vec(B, us[2])
    z_duhamel = [t0[i] + t1[i] + t2[i] + t3[i] for i in range(2)]
    assert z == z_duhamel
    return [str(x) for x in z]


def check_discrete_lyapunov_koopman_stability():
    # Verify exact discrete Lyapunov contraction A^T P A - P = -Q < 0 for upper-triangular Schur matrix A!
    # A = [[1/2, 1/4], [0, 1/3]], choose diagonal/symmetric P = [[4, 0], [0, 9]]:
    A = [[Fraction(1, 2), Fraction(1, 4)], [Fraction(0), Fraction(1, 3)]]
    P = [[Fraction(4), Fraction(0)], [Fraction(0), Fraction(9)]]
    AT = [[A[j][i] for j in range(2)] for i in range(2)]
    ATPA = mat_mul(AT, mat_mul(P, A))
    Q = [[P[i][j] - ATPA[i][j] for j in range(2)] for i in range(2)]
    # Check Q is strictly positive definite via Sylvester minors: Q[0][0] > 0 and det(Q) > 0!
    detQ = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
    assert Q[0][0] > 0 and detQ > 0
    # Verify monotone energy decrease V(z_{k+1}) < V(z_k) over 4 zero-input steps!
    z = [Fraction(3), Fraction(-2)]
    v_prev = sum(z[i] * P[i][j] * z[j] for i in range(2) for j in range(2))
    for _ in range(4):
        z = mat_vec(A, z)
        v_cur = sum(z[i] * P[i][j] * z[j] for i in range(2) for j in range(2))
        assert v_cur < v_prev
        v_prev = v_cur
    return str(detQ), str(v_prev)


def check_zscore_standardization_moments():
    # Eq: zhat_k = Sigma^{-1} (z_k - mu): exact centered mean = 0 and invariant affine covariance scaling!
    samples = [Fraction(1, 2), Fraction(3, 2), Fraction(7, 2), Fraction(5, 2)]
    mu = sum(samples) / len(samples)
    assert mu == 2
    centered = [x - mu for x in samples]
    assert sum(centered) == 0
    # Affine transform z' = alpha * z + beta preserves normalized z-score identically for alpha > 0
    alpha, beta = Fraction(5, 3), Fraction(11, 4)
    shifted = [alpha * x + beta for x in samples]
    mu_s = sum(shifted) / len(shifted)
    assert all((s - mu_s) / alpha == (x - mu) for s, x in zip(shifted, samples))
    return str(mu), len(samples)


def main():
    r1 = check_koopman_lifted_rollout_linearity()
    r2 = check_discrete_lyapunov_koopman_stability()
    r3 = check_zscore_standardization_moments()
    cert = {
        "paper": "2612.09952",
        "title": "Tracking in a Pneumatic Soft Robot with Learned Koopman Controllers",
        "checks": 3,
        "duhamel_z3": r1,
        "lyap_detQ": r2[0],
        "zscore_mu": r3[0],
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 Z3={r1} DETQ={r2[0]} MU={r3[0]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
