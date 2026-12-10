"""Exact zero-float verifier for arXiv:2612.09000 (Quadratic Bogolyubov & Quantum)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def eval_quad_f2(a_mat: list[list[int]], b_vec: list[int], c: int, x: int, n: int) -> int:
    bits = [(x >> i) & 1 for i in range(n)]
    q_val = c
    for i in range(n):
        q_val ^= b_vec[i] * bits[i]
        for j in range(n):
            q_val ^= a_mat[i][j] * bits[i] * bits[j]
    return q_val & 1


def main() -> None:
    checks_passed = 0

    # Check 1: Polarized bilinear form B_q(u, v) independence of x & bilinearity over F_2^n (eq:bilinear_def)
    n = 4
    a_mat = [
        [1, 1, 0, 1],
        [0, 0, 1, 0],
        [1, 1, 1, 1],
        [0, 1, 0, 1],
    ]
    b_vec = [1, 0, 1, 1]
    c = 1

    def bq(u: int, v: int, x: int) -> int:
        return (
            eval_quad_f2(a_mat, b_vec, c, x ^ u ^ v, n)
            ^ eval_quad_f2(a_mat, b_vec, c, x ^ u, n)
            ^ eval_quad_f2(a_mat, b_vec, c, x ^ v, n)
            ^ eval_quad_f2(a_mat, b_vec, c, x, n)
        ) & 1

    for u in (1, 3, 6, 11):
        for v in (2, 5, 9, 14):
            vals = {bq(u, v, x) for x in range(16)}
            assert len(vals) == 1  # independent of x!
            for w in (4, 7):
                assert bq(u ^ w, v, 0) == (bq(u, v, 0) ^ bq(w, v, 0))  # linear in u!
                assert bq(u, v ^ w, 0) == (bq(u, v, 0) ^ bq(u, w, 0))  # linear in v!
    checks_passed += 1

    # Check 2: Third directional derivative vanishes identically sum_{omega in {0,1}^3} q(x + omega.h) == 0 (eq:quad)
    h1, h2, h3 = 3, 5, 10
    for x in range(16):
        tot = 0
        for o1 in (0, 1):
            for o2 in (0, 1):
                for o3 in (0, 1):
                    tot ^= eval_quad_f2(a_mat, b_vec, c, x ^ (o1 * h1) ^ (o2 * h2) ^ (o3 * h3), n)
        assert tot == 0
    checks_passed += 1

    # Check 3: Quadratic Walsh bias triangle inequality sum_b |E[(1_A - delta)1_{q=b}]| >= |E[(1_A - delta)(-1)^q]| (eq 27)
    # Partition of N=16 elements into W where q=0 on 10 elements (6 in A) and q=1 on 6 elements (1 in A)
    w_size = 16
    delta = Fraction(7, 16)
    e0 = Fraction(6, 16) - delta * Fraction(10, 16)
    e1 = Fraction(1, 16) - delta * Fraction(6, 16)
    lhs = abs(e0) + abs(e1)
    rhs = abs(e0 - e1)
    assert lhs >= rhs == Fraction(13, 64)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09000",
        "checks": checks_passed,
        "bias_rhs": str(rhs),
        "n_dim": n,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
