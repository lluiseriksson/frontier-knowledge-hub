"""Exact zero-float verifier for arXiv:2612.08923 (Subinterval Trace Codes)."""
from __future__ import annotations

import hashlib
import itertools
import json
import math


def count_maximal_subintervals(sel: tuple[int, ...]) -> int:
    # sel is sorted 1-based subset
    if not sel:
        return 0
    runs = 1
    for i in range(1, len(sel)):
        if sel[i] != sel[i - 1] + 1:
            runs += 1
    return runs


def main() -> None:
    checks_passed = 0

    # Check 1: Exact combinatorial count N_t(M, k) = binom(k-1, t-1) * binom(M-k+1, t) (prop:count, eq:count)
    for m in range(3, 9):
        for k in range(1, m + 1):
            by_t: dict[int, int] = {}
            for sel in itertools.combinations(range(1, m + 1), k):
                t = count_maximal_subintervals(sel)
                by_t[t] = by_t.get(t, 0) + 1
            max_t = min(k, m - k + 1)
            for t in range(1, max_t + 1):
                exact_formula = math.comb(k - 1, t - 1) * math.comb(m - k + 1, t)
                assert by_t.get(t, 0) == exact_formula
            assert sum(by_t.values()) == math.comb(m, k)
    n_test = math.comb(4 - 1, 2 - 1) * math.comb(8 - 4 + 1, 2)  # M=8, k=4, t=2 -> 3*10 = 30
    assert n_test == 30
    checks_passed += 1

    # Check 2: Cyclotomic cosets C_j = {j*2^s mod N : 0 <= s < e_j} partition Z_N (eq:cyc)
    coset_partitions: dict[int, int] = {}
    for big_n in (7, 15, 31):
        seen: set[int] = set()
        coset_sizes: list[int] = []
        for j in range(big_n):
            if j in seen:
                continue
            c = []
            cur = j
            while cur not in c:
                c.append(cur)
                cur = (cur * 2) % big_n
            assert all(x not in seen for x in c)
            seen.update(c)
            coset_sizes.append(len(c))
        assert len(seen) == big_n and sum(coset_sizes) == big_n
        coset_partitions[big_n] = len(coset_sizes)
    assert coset_partitions == {7: 3, 15: 5, 31: 7}
    checks_passed += 1

    # Check 3: Binary field trace T_e^{(2)}(x) = sum_{l=0}^{e-1} x^{2^l} over GF(2^4) (eq:trace)
    # Modulus f(x) = x^4 + x + 1 -> mask 0b10011 = 19
    def gf16_mul(a: int, b: int) -> int:
        res = 0
        for _ in range(4):
            if b & 1:
                res ^= a
            hi = a & 8
            a = (a << 1) & 15
            if hi:
                a ^= 3  # x^4 == x + 1 -> 0b0011
            b >>= 1
        return res

    def gf16_trace(x: int) -> int:
        acc = x
        cur = x
        for _ in range(3):
            cur = gf16_mul(cur, cur)
            acc ^= cur
        return acc

    tr_vals = [gf16_trace(x) for x in range(16)]
    assert all(t in (0, 1) for t in tr_vals)
    assert tr_vals.count(0) == 8 and tr_vals.count(1) == 8
    for x in range(16):
        for y in range(16):
            assert gf16_trace(x ^ y) == (gf16_trace(x) ^ gf16_trace(y))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08923",
        "checks": checks_passed,
        "n_8_4_2": n_test,
        "coset_counts": str(coset_partitions),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
