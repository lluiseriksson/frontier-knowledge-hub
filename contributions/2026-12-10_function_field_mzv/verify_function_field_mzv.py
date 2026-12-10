"""Exact zero-float verifier for arXiv:2612.09068 (Function Field MZV Vanishing)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def mod_p_power_sum(p: int, k: int) -> int:
    # Note 0^0 is convention 0 in summation over nonzeros? Wait: for k >= 1, 0^k = 0; for k == 0, sum_{f in F_p} 1 = p === 0 mod p!
    if k == 0:
        return p % p
    return sum(pow(f, k, p) for f in range(p)) % p


def lucas_multinomial_mod_p(total: int, parts: list[int], p: int) -> int:
    # Multinomial mod p via iterative binomial coefficients and Lucas theorem
    rem = total
    prod = 1
    for m in parts:
        # binom(rem, m) mod p via base-p digits
        r_tmp, m_tmp = rem, m
        while r_tmp > 0 or m_tmp > 0:
            prod = (prod * math.comb(r_tmp % p, m_tmp % p)) % p
            r_tmp //= p
            m_tmp //= p
        rem -= m
    return prod


def is_carry_free(parts: list[int], p: int) -> bool:
    s = sum(parts)
    x = s
    pos = 0
    ps = list(parts)
    while any(v > 0 for v in ps) or x > 0:
        if sum(v % p for v in ps) != (x % p):
            return False
        ps = [v // p for v in ps]
        x //= p
        pos += 1
    return True


def main() -> None:
    checks_passed = 0

    # Check 1: Finite field F_p power sum identity sum_{f in F_p} f^k == -1 (p-1 | k, k>=1) else 0
    for p in (3, 5, 7):
        for k in range(0, 2 * p + 1):
            val = mod_p_power_sum(p, k)
            expected = (p - 1) if (k >= 1 and k % (p - 1) == 0) else 0
            assert val == expected
    checks_passed += 1

    # Check 2: Carry-free decomposition & Lucas nonvanishing mod p criterion (eq:carry free decomposition)
    p = 5
    neg_s = 12  # e.g. s = -12
    # Check partitions (m0, m1) with m0 + m1 = 12, m1 > 0, (p-1)=4 | m1: m1 in {4, 8, 12}
    # Base-5 expansion of 12 is (2, 2)_5 -> m1 = 8 (1, 3)_5 has carry with m0 = 4; m1 = 12 (2, 2)_5 -> m0 = 0 is carry-free!
    carry_free_sols = []
    for m1 in (4, 8, 12):
        m0 = neg_s - m1
        cf = is_carry_free([m0, m1], p)
        binom_mod = lucas_multinomial_mod_p(neg_s, [m0, m1], p)
        assert (binom_mod != 0) == cf
        if cf:
            carry_free_sols.append((m0, m1))
    assert carry_free_sols == [(0, 12)]
    checks_passed += 1

    # Check 3: Carlitz / Goss-type F_p[t] vanishing condition for negative multiple zeta indices (main thoerem_1)
    # Check when n = 2 and -s < 2*(p-1): no carry-free decomposition with m1, m2 > 0, (p-1)|m_j => U_2(-s) empty => S_{d_2}(s) == 0!
    p_v = 5
    empty_witnesses = []
    for neg_s_small in range(1, 2 * (p_v - 1)):
        found = any(
            m1 > 0 and m2 > 0 and m1 % (p_v - 1) == 0 and m2 % (p_v - 1) == 0 and is_carry_free([neg_s_small - m1 - m2, m1, m2], p_v)
            for m1 in range(1, neg_s_small + 1)
            for m2 in range(1, neg_s_small - m1 + 1)
        )
        assert not found
        empty_witnesses.append(neg_s_small)
    assert len(empty_witnesses) == 7
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09068",
        "checks": checks_passed,
        "carry_free_sols_12_p5": carry_free_sols,
        "empty_witness_count": len(empty_witnesses),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
