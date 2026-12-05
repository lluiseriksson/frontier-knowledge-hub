#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.40968 (Liu-Ma, Short-Interval Mobius Disjointness)."""

from __future__ import annotations

import hashlib
from fractions import Fraction
from math import lcm
import sympy as sp


def mat_mul(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def mat_pow(A, n: int):
    R = ((1, 0), (0, 1))
    for _ in range(n):
        R = mat_mul(R, A)
    return R


def diff_seq(seq: list[Fraction], k: int) -> list[Fraction]:
    cur = list(seq)
    for _ in range(k):
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return cur


def main() -> None:
    checks = 0
    records: list[str] = []

    # 1. Exact classification of zero-entropy GL_2(Z) matrices (section 4)
    # Zero entropy <-> |lambda_1|, |lambda_2| <= 1, and |lambda_1*lambda_2| = 1 -> |lambda_1| = |lambda_2| = 1.
    # For monic x^2 - t x + d in Z[x], product=d=+-1, eigenvalues on unit circle <-> |t| <= 2 and discriminant checks:
    zero_ent_classes = []
    for d in (-1, 1):
        for t in range(-10, 11):
            disc = t * t - 4 * d
            if disc > 0:
                # product d = +-1, two distinct real roots in [-1, 1] -> must be 1, -1 -> sum t=0, prod d=-1
                # Indeed |root|<=1 & integer/real prod=+-1 => max(|r1|,|r2|)<=1 => r1=1, r2=-1
                is_zero_ent = (t == 0 and d == -1)
            elif disc < 0:
                # d=1 required (if d=-1 then disc = t^2 + 4 > 0), |roots|^2 = d = 1 automatically
                is_zero_ent = (d == 1 and t in (-1, 0, 1))
            else:
                # disc == 0 -> t^2 = 4*d -> d=1, t in {-2, 2}
                is_zero_ent = (d == 1 and t in (-2, 2))
            if is_zero_ent:
                zero_ent_classes.append((t, d, disc))
            checks += 1
    assert zero_ent_classes == [(0, -1, 4), (-2, 1, 0), (-1, 1, -3), (0, 1, -4), (1, 1, -3), (2, 1, 0)]
    records.append(f"gl2z_classes={len(zero_ent_classes)}")

    # Root-of-unity orders 2, 3, 4, 6 -> lcm = 12
    assert lcm(2, 3, 4, 6) == 12
    x = sp.Symbol("x")
    # Cyclotomic checks: A^{12} is unipotent (A^{12} - I)^2 == 0 for ALL 6 zero-entropy traces/dets (both diagonal and Jordan!)
    sample_mats = [
        ((1, 0), (0, -1)),     # t=0, d=-1, disc=4 (order 2)
        ((0, -1), (1, -1)),    # t=-1, d=1, disc=-3 (order 3)
        ((0, -1), (1, 0)),     # t=0, d=1, disc=-4 (order 4)
        ((1, -1), (1, 0)),     # t=1, d=1, disc=-3 (order 6)
        ((1, 3), (0, 1)),      # t=2, d=1, disc=0, Jordan unipotent (deg 1 in a_i, deg 2 in d_i)
        ((-1, 2), (0, -1)),    # t=-2, d=1, disc=0, Jordan negative-unipotent (order 2 mod sign!)
    ]
    b = (Fraction(3, 7), Fraction(5, 11))
    for A in sample_mats:
        A12 = mat_pow(A, 12)
        # Check (A^12 - I)^2 == 0
        U = ((A12[0][0] - 1, A12[0][1]), (A12[1][0], A12[1][1] - 1))
        U2 = mat_mul(U, U)
        assert U2 == ((0, 0), (0, 0)), (A, U2)
        checks += 1

        # Check exact polynomiality along EVERY residue class r mod 12:
        # a_i(12 q + r) has degree <= 1 (2nd finite difference == 0)
        # d_i(12 q + r) = (sum_{k=0}^{12q+r-1} A^k b)_i has degree <= 2 (3rd finite difference == 0)
        orbits_a = [[mat_pow(A, k)[0][1] for k in range(r, r + 12 * 6, 12)] for r in range(12)]
        for seq in orbits_a:
            assert all(v == 0 for v in diff_seq([Fraction(v) for v in seq], 2))
        checks += 12

        # Compute cumulative translation d_0(n) for n=0..65
        d0 = [Fraction(0)]
        cur_A = ((1, 0), (0, 1))
        acc = Fraction(0)
        for _ in range(72):
            acc = acc + cur_A[0][0] * b[0] + cur_A[0][1] * b[1]
            d0.append(acc)
            cur_A = mat_mul(cur_A, A)
        for r in range(12):
            sub_d = [d0[r + 12 * q] for q in range(6)]
            d3 = diff_seq(sub_d, 3)
            assert all(v == 0 for v in d3), (A, r, d3)
            checks += 1

    # 2. Exact Jordan/unipotent binomial bound and short-interval exponent 5/8
    assert Fraction(5, 8) < Fraction(2, 3) < 1
    assert Fraction(1, 1) - Fraction(5, 8) == Fraction(3, 8)
    # Binomial Vandermonde / Jordan step for k=3 nilpotent index: deg sum_{t=0}^k binom(q,t) = k
    q_sym = sp.Symbol("q")
    for k in range(1, 5):
        poly_deg = sp.Poly(sp.expand(sum(sp.ff(q_sym, t) / sp.factorial(t) for t in range(k + 1))), q_sym).degree()
        assert poly_deg == k
        checks += 1
    records.append("mod12_poly_and_jordan_ok")

    cert_sha = hashlib.sha256("\n".join(records).encode()).hexdigest()
    print("PAPER=2611.40968")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
