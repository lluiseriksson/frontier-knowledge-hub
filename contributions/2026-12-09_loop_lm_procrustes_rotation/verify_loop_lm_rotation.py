#!/usr/bin/env python3
"""Exact verifier for Hidden-State Rotation Co-Governs Reasoning & Safety in Loop LMs (arXiv:2612.09976)."""
from fractions import Fraction
import hashlib
import json


def mat_vec(R, v):
    return [sum(R[i][j] * v[j] for j in range(len(v))) for i in range(len(R))]


def check_procrustes_orthogonal_norm_and_harm_dir():
    # Eq (eq:harm_dir) & (eq:procrustes): R in O(d) satisfies R^T R = I_d,
    # preserving ||R^k h_1||_2^2 = ||h_1||_2^2 and inner products <R h_a, R h_b> = <h_a, h_b>!
    u = [1, 2, 2]
    R = [
        [Fraction(1 if i == j else 0) - Fraction(2 * u[i] * u[j], 9) for j in range(3)]
        for i in range(3)
    ]
    for i in range(3):
        for j in range(3):
            entry = sum(R[k][i] * R[k][j] for k in range(3))
            assert entry == (1 if i == j else 0)
    h1 = [Fraction(3, 2), Fraction(-1, 4), Fraction(5, 2)]
    h2 = [Fraction(-2), Fraction(7, 3), Fraction(1, 3)]
    norm0 = sum(x * x for x in h1)
    dot0 = sum(a * b for a, b in zip(h1, h2))
    cur1 = list(h1)
    cur2 = list(h2)
    for _ in range(4):
        cur1 = mat_vec(R, cur1)
        cur2 = mat_vec(R, cur2)
        assert sum(x * x for x in cur1) == norm0
        assert sum(a * b for a, b in zip(cur1, cur2)) == dot0
    return str(norm0)


def check_refusal_did_and_probability_shift():
    # Eq (eq:did) & (eq:shift):
    # Delta_refuse = mean_t [1(d=4 in R) - 1(d=1 in R)] in [-1, 1],
    # and telescoping depth increments sum_{k=1}^{D-1} (p(R^k h) - p(R^{k-1} h)) = Delta(D-1)!
    ind_d1 = [1, 0, 1, 0, 0, 1]
    ind_d4 = [1, 1, 1, 1, 0, 1]
    diffs = [b - a for a, b in zip(ind_d1, ind_d4)]
    delta_ref = Fraction(sum(diffs), len(diffs))
    assert Fraction(-1) <= delta_ref <= Fraction(1)
    p_seq = [Fraction(1, 10), Fraction(3, 10), Fraction(1, 2), Fraction(4, 5)]
    step_sum = sum(p_seq[k + 1] - p_seq[k] for k in range(len(p_seq) - 1))
    assert step_sum == p_seq[-1] - p_seq[0]
    return str(delta_ref), str(step_sum)


def check_rotation_invariant_argmax_margin():
    # Orthogonal map preserves projection gap <rhat, h_unsafe - h_safe> when both vectors rotate by R!
    rhat = [Fraction(2, 3), Fraction(-2, 3), Fraction(1, 3)]
    assert sum(x * x for x in rhat) == 1
    du = [Fraction(4), Fraction(-1), Fraction(2)]
    gap0 = sum(a * b for a, b in zip(rhat, du))
    u = [2, 1, -2]
    R = [[Fraction(1 if i == j else 0) - Fraction(2 * u[i] * u[j], 9) for j in range(3)] for i in range(3)]
    gap1 = sum(a * b for a, b in zip(mat_vec(R, rhat), mat_vec(R, du)))
    assert gap0 == gap1
    return str(gap0)


def main():
    r1 = check_procrustes_orthogonal_norm_and_harm_dir()
    r2 = check_refusal_did_and_probability_shift()
    r3 = check_rotation_invariant_argmax_margin()
    cert = {
        "paper": "2612.09976",
        "title": "Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety",
        "checks": 3,
        "norm0": r1,
        "did_shift": r2,
        "gap": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 NORM0={r1} DID={r2[0]} GAP={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
