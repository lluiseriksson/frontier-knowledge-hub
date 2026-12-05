#!/usr/bin/env python3
"""Exact integer/rational verification for arXiv:2611.27239 (The power of enumerations)."""

from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction


def cantor_pair(e: int, i: int) -> int:
    return ((e + i) * (e + i + 1)) // 2 + e


def check_cantor_and_dense_margin() -> int:
    checks = 0
    seen = set()
    for e in range(15):
        for i in range(15):
            code = cantor_pair(e, i)
            assert code not in seen
            seen.add(code)
            checks += 1

    # Stage s+1 = <e, i>, length k = i + s + 1: 2^(s+1) extensions vs at most s forbidden strings.
    for s in range(0, 40):
        avail = 1 << (s + 1)
        assert avail >= s + 2
        assert avail - s >= 2
        checks += 1
    return checks


def is_thick_prefix(bits: tuple[int, ...]) -> bool:
    assert len(bits) % 2 == 0
    for j in range(0, len(bits), 2):
        if bits[j] == 0 and bits[j + 1] == 0:
            return False
    return True


def check_thick_coding() -> int:
    checks = 0
    for m in range(1, 6):
        thick_count = 0
        coded_count = 0
        for bits in itertools.product((0, 1), repeat=2 * m):
            if is_thick_prefix(bits):
                thick_count += 1
                is_strict_code = all(bits[2 * j] + bits[2 * j + 1] == 1 for j in range(m))
                if is_strict_code:
                    coded_count += 1
        assert thick_count == 3 ** m
        assert coded_count == 2 ** m
        assert coded_count <= thick_count
        checks += 1

    # Verify exact enumeration decoding invariance across all arrival orderings for m = 3
    for msg in itertools.product((0, 1), repeat=3):
        # 0 -> pair 01 (2j+1 in Y); 1 -> pair 10 (2j in Y)
        y_elems = [2 * j + (1 - msg[j]) for j in range(3)]
        for perm in itertools.permutations(y_elems):
            # Decode by first appearance per slot j: since only one of {2j, 2j+1} is in Y,
            # bit j is 0 iff 2j+1 appears before 2j (i.e. 2j+1 appears at all).
            decoded = tuple(0 if (2 * j + 1) in perm else 1 for j in range(3))
            assert decoded == msg
            checks += 1
    return checks


def check_chebyshev_dim1() -> int:
    checks = 0
    # Exact coin-flip Chebyshev verification on small dyadic sizes n in {4, 8, 12}
    for half in (2, 4, 6):
        n = 2 * half
        mu = Fraction(n, 2)
        var = Fraction(n, 4)
        total_outcomes = 1 << n
        # Compute exact binomial probabilities via Pascal counts
        binom = [1]
        for _ in range(n):
            binom = [1] + [binom[k] + binom[k + 1] for k in range(len(binom) - 1)] + [1]
        exact_mean = sum(Fraction(k * binom[k], total_outcomes) for k in range(n + 1))
        exact_var = sum(Fraction(binom[k], total_outcomes) * (k - mu) ** 2 for k in range(n + 1))
        assert exact_mean == mu
        assert exact_var == var
        for t in (1, 2, 3):
            tail_prob = sum(Fraction(binom[k], total_outcomes) for k in range(n + 1) if abs(k - mu) >= t)
            cheb_bound = var / (t * t)
            assert tail_prob <= cheb_bound
            checks += 1

    # Exact rational bound for s = 3*m: n = 2^(3m+1), t = 2^(2m) => n / (4*t^2) = 2^{-(m+1)}
    partial_sum = Fraction(0)
    for m in range(1, 13):
        n = 1 << (3 * m + 1)
        t = 1 << (2 * m)
        bound = Fraction(n, 4 * t * t)
        assert bound == Fraction(1, 1 << (m + 1))
        # Also verify Lemma 3.2 block length n = 2^k, t = 2^(2k/3) for k = 3*m
        n_paper = 1 << (3 * m)
        t_paper = 1 << (2 * m)
        bound_paper = Fraction(n_paper, 4 * t_paper * t_paper)
        assert bound_paper == Fraction(1, 4 * (1 << m))
        partial_sum += bound_paper
        assert partial_sum == Fraction(1, 4) * (1 - Fraction(1, 1 << m))
        checks += 1
    return checks


def main() -> None:
    c_cd = check_cantor_and_dense_margin()
    c_tc = check_thick_coding()
    c_ch = check_chebyshev_dim1()
    total = c_cd + c_tc + c_ch
    payload = json.dumps({"cantor_dense": c_cd, "thick_coding": c_tc, "chebyshev_dim1": c_ch, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CANTOR_DENSE_CHECKS={c_cd}")
    print(f"THICK_CODING_CHECKS={c_tc}")
    print(f"CHEBYSHEV_CHECKS={c_ch}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
