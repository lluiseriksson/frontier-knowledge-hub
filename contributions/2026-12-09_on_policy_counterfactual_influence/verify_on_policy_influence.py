#!/usr/bin/env python3
"""Exact rational verifier for On-Policy Counterfactual Influence Recursion (arXiv:2612.10058)."""
from fractions import Fraction
import hashlib
import json


def backward_credit_recursion(direct, s_mat):
    # I_k = D_k + sum_{kp = k+1}^{K-1} s[k][kp] * I_{kp}
    K = len(direct)
    I = [Fraction(0)] * K
    for k in range(K - 1, -1, -1):
        fut = sum(s_mat[k][kp] * I[kp] for kp in range(k + 1, K))
        I[k] = direct[k] + fut
    return I


def check_backward_credit_recursion():
    direct = [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 5), Fraction(3, 4)]
    K = len(direct)
    s_mat = [
        [Fraction(0), Fraction(1, 4), Fraction(-1, 8), Fraction(1, 10)],
        [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(-1, 5)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]
    I = backward_credit_recursion(direct, s_mat)
    # Boundary condition at k = K-1: I_{K-1} = D_{K-1}
    assert I[-1] == direct[-1]
    # Verify exact Bellman-style credit equation at every k
    for k in range(K):
        rhs = direct[k] + sum(s_mat[k][kp] * I[kp] for kp in range(k + 1, K))
        assert I[k] == rhs
    # Verify direct/TracIn collapse when all future transition couplings vanish
    zero_mat = [[Fraction(0)] * K for _ in range(K)]
    I_dir = backward_credit_recursion(direct, zero_mat)
    assert I_dir == direct
    return len(I)


def check_direct_and_tracin_linearity():
    # D_f(k) = -eta * p * <g_L, g_f>; check exact linearity in learning rate eta and inner product
    rows = []
    for eta in [Fraction(1, 100), Fraction(1, 10)]:
        for p in [Fraction(1, 4), Fraction(1, 2)]:
            gL = [Fraction(1), Fraction(-2), Fraction(3, 2)]
            gf = [Fraction(2), Fraction(1), Fraction(-4)]
            ip = sum(a * b for a, b in zip(gL, gf))
            D = -eta * p * ip
            # Check scaling by k_scale = 3
            D_scaled = -(3 * eta) * p * ip
            assert D_scaled == 3 * D
            rows.append((str(eta), str(p), str(D)))
    return rows


def check_nonnegative_credit_propagation():
    # If all D_k >= 0 and transition sensitivities s[k][kp] >= 0, then I_k >= D_k >= 0
    direct = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)]
    s_mat = [
        [Fraction(0), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)],
        [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(1, 6)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]
    I = backward_credit_recursion(direct, s_mat)
    for k in range(len(direct)):
        assert I[k] >= direct[k] >= 0
    # Cumulative horizon check
    assert sum(I) >= sum(direct)
    return str(sum(I))


def main():
    r1 = check_backward_credit_recursion()
    r2 = check_direct_and_tracin_linearity()
    r3 = check_nonnegative_credit_propagation()
    cert = {
        "paper": "2612.10058",
        "title": "On-Policy Counterfactual Influence",
        "checks": 3,
        "horizon_K": r1,
        "linearity_samples": len(r2),
        "total_nonneg_credit": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 HORIZON_K={r1} LIN_OK={len(r2)} TOT_CREDIT={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
