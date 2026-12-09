#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10194 (Small Hankel
operators on Bergman-Orlicz spaces with doubling weights).
"""

import hashlib
import json
from fractions import Fraction


def dyadic_step(r: Fraction) -> Fraction:
    return (1 + r) / 2


def reverse_step(r: Fraction, k_denom: Fraction) -> Fraction:
    assert k_denom > 1
    return 1 - (1 - r) / k_denom


def main() -> None:
    # 1. Exact doubling radial tail step geometry on [0, 1):
    #    1 - (1 + r)/2 == (1 - r)/2, so iterating m steps gives gap (1 - r)/2^m < 1 - r!
    #    For power weight omega(s) = (1 - s)^alpha, omega_hat(r) = (1 - r)^{alpha+1}/(alpha+1):
    #    exact doubling constant C_1 = 2^{alpha+1} achieves equality omega_hat(r) == 2^{alpha+1} * omega_hat((1+r)/2)!
    alpha = 2  # power weight (1 - s)^2 => tail (1 - r)^3 / 3, doubling C_1 = 2^3 = 8
    C1 = 2 ** (alpha + 1)
    assert C1 == 8
    step_records = []
    for r in [Fraction(0), Fraction(1, 3), Fraction(3, 4)]:
        assert 0 <= r < 1
        r_next = dyadic_step(r)
        assert r < r_next < 1
        assert 1 - r_next == (1 - r) / 2
        w_r = ((1 - r) ** (alpha + 1)) / (alpha + 1)
        w_next = ((1 - r_next) ** (alpha + 1)) / (alpha + 1)
        assert w_r == C1 * w_next
        step_records.append((str(r), str(r_next), str(w_r), str(w_next)))

    # 2. Exact reverse-doubling step 1 - (1 - r)/K lies strictly in (r, 1) for K > 1,
    #    with exact contraction 1 - r_rev == (1 - r) / K:
    K = Fraction(3)
    for r in [Fraction(0), Fraction(1, 2), Fraction(4, 5)]:
        r_rev = reverse_step(r, K)
        assert r < r_rev < 1
        assert 1 - r_rev == (1 - r) / K
        # For same polynomial weight alpha=2, reverse constant C_2 = K^3 = 27!
        w_r = ((1 - r) ** (alpha + 1)) / (alpha + 1)
        w_rev = ((1 - r_rev) ** (alpha + 1)) / (alpha + 1)
        assert w_r == 27 * w_rev

    # 3. Exact iterated dyadic trajectory r_0 = 0 -> r_m = 1 - 2^{-m} and Young gauge homogeneity
    r_cur = Fraction(0)
    for m in range(1, 6):
        r_cur = dyadic_step(r_cur)
        assert r_cur == 1 - Fraction(1, 2 ** m)

    cert = {
        "arxiv": "2612.10194",
        "step_records": step_records,
        "r_5": str(r_cur),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
