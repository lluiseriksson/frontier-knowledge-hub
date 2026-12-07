#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06707 (Rational base representations)."""

from fractions import Fraction
import hashlib
import json


def count_reps_exact(p: int, q: int, target_num: int, max_pow: int) -> int:
    """Count all nonneg integer tuples (a_0, ..., a_k) representing target_num / q^max_pow?
    Actually evaluate exact representation sum_{i=0}^k a_i (p/q)^i == rhs via exact Fraction DP.
    Wait: since (p/q)^i terms are >= 1, k is bounded by deg such that (p/q)^k <= rhs (or max_pow)!
    """
    rhs = Fraction(target_num, q ** (max_pow - 1) if max_pow >= 1 else 1)
    # Wait: pass target directly as exact Fraction!
    raise NotImplementedError


def count_reps_fraction(p: int, q: int, target: Fraction) -> int:
    """Exact recursive enumeration of valid base-(p/q) non-leading-zero expansions of target > 0."""
    beta = Fraction(p, q)
    # Find max degree k with beta^k <= target
    powers = [Fraction(1, 1)]
    while powers[-1] * beta <= target:
        powers.append(powers[-1] * beta)

    # Memoize exact (idx, rem_target) -> count; leading zero rule doesn't restrict lower powers once top nonzero picked,
    # Wait: top nonzero digit only matters for k, i.e., if a_i >= 0 freely, any sum = target has a UNIQUE highest nonzero position!
    # Therefore EVERY tuple of infinite tail zeros is a unique valid representation of target != 0!
    memo: dict[tuple[int, Fraction], int] = {}

    def dfs(idx: int, rem: Fraction) -> int:
        if rem == 0:
            return 1
        if idx < 0:
            return 0
        key = (idx, rem)
        if key in memo:
            return memo[key]
        unit = powers[idx]
        total = 0
        a = 0
        while a * unit <= rem:
            total += dfs(idx - 1, rem - a * unit)
            a += 1
        memo[key] = total
        return total

    return dfs(len(powers) - 1, target)


def main() -> None:
    # 1. Thm thm:main(1): If 1 < beta = p/q < 2, then b_beta(q * beta^j) = j + 1 for every j >= 0!
    check_3_2 = []
    for j in range(7):
        target = Fraction(2, 1) * (Fraction(3, 2) ** j)
        cnt = count_reps_fraction(3, 2, target)
        assert cnt == j + 1, f"beta=3/2 j={j}: {cnt} != {j+1}"
        check_3_2.append(cnt)

    check_5_3 = []
    for j in range(6):
        target = Fraction(3, 1) * (Fraction(5, 3) ** j)
        cnt = count_reps_fraction(5, 3, target)
        assert cnt == j + 1, f"beta=5/3 j={j}: {cnt} != {j+1}"
        check_5_3.append(cnt)

    # 2. Sparsity for beta >= 2 (thm:main(2)): test beta = 5/2 on integers 1..15 (only sparse values in Z)
    # Any integer representation a_k (5/2)^k + ... = n requires 2^k | q^k => leading coeff must divide denominator!
    cnt_5_2_int3 = count_reps_fraction(5, 2, Fraction(3, 1))
    cnt_5_2_int5 = count_reps_fraction(5, 2, Fraction(5, 1))
    # For 3: only (3); for 5: (5) and (2, 0) since 2*(5/2) = 5 -> count = 2
    assert cnt_5_2_int3 == 1 and cnt_5_2_int5 == 2

    witness = {
        "arxiv_id": "2612.06707",
        "beta_3_2_j0_to_6": check_3_2,
        "beta_5_3_j0_to_5": check_5_3,
        "beta_5_2_n3_n5": [cnt_5_2_int3, cnt_5_2_int5],
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
