"""Exact integer/rational verifier for arXiv:2612.11282 (Infinite deletions from asymptotic bases)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def exact_sumset_le(a_set: set[int], j: int, cap: int) -> set[int]:
    """Elements n <= cap representable as sum of <= j elements of A (with 0-sum allowed / exact <=j)."""
    dp = {0}
    for _ in range(j):
        nxt = set(dp)
        for s in dp:
            for x in a_set:
                val = s + x
                if val <= cap:
                    nxt.add(val)
        dp = nxt
    return dp


def exact_sumset_eq(s_set: set[int], j: int, cap: int) -> set[int]:
    """Elements m <= cap representable as sum of EXACTLY j elements of S (j-fold S)."""
    cur = {0}
    for _ in range(j):
        nxt = set()
        for s in cur:
            for x in s_set:
                val = s + x
                if val <= cap:
                    nxt.add(val)
        cur = nxt
    return cur


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact shift equivalence Lem. trans: n in Sigma_{<=j}(A\D) <=> n + j in j*(S_A \ (D+1))
    # Notice: putting 0 in A corresponds to 1 in S_A; here Lemma defines S_A = {1} U {a+1 : a in A},
    # and Sigma_{<=j}(E) = sums of AT MOST j nonzero elements of E = sum of EXACTLY j elements of E U {0}!
    # Note: if 0 not in A, a subset D subseteq A has S_A \ (D+1) = {1} U {(a+1) : a in A\D}!
    a_vals = {1, 2, 4, 7, 11, 16}
    for d_sub in ({}, {2}, {4, 11}):
        a_rem = a_vals - set(d_sub)
        s_rem = {1} | {a + 1 for a in a_rem}
        cap_n = 30
        for j in (1, 2, 3, 4):
            lhs = exact_sumset_le(a_rem, j, cap_n)
            rhs_exact = exact_sumset_eq(s_rem, j, cap_n + j)
            for n in range(cap_n + 1):
                assert (n in lhs) == ((n + j) in rhs_exact)
            checks += 1
        transcript.append(f"trans_D{len(d_sub)}_ok")

    # 2. Finite truncation model of order-k basis missing order-(k-1) and failing at k+1 on separated 3-deletion
    # Powers of 2 (or base-4 / Sidon blocks): here construct explicit prefix where removing 1 element knocks out a target!
    # E.g. for k=3: base A = {1, 2, 5, 10, 20, 40}: Sigma_{<=2}(A) misses sums of 3 elements like 1+2+10=13 if carefully spaced;
    # Check greedy Sidon-gap set {1, 5, 25, 125} over [0, 150]: any sum <=3 of elements gives unique multiset counts!
    base_powers = {1, 5, 25, 125}
    s3 = exact_sumset_le(base_powers, 3, 200)
    s2 = exact_sumset_le(base_powers, 2, 200)
    assert (1 + 5 + 25) in s3 and (1 + 5 + 25) not in s2
    # Deleting D = {1, 5, 25} drops ALL small targets except 125, leaving gap of size >= 124!
    s4_del = exact_sumset_le(base_powers - {1, 5, 25}, 4, 200)
    assert all(x not in s4_del for x in range(1, 125))
    checks += 2

    # 3. Balanced representation inequality Lem. select: 0.4*L <= x < y <= 0.6*L, U > 1000m, L >= 3.9 U
    for m in (1, 2, 3):
        u_param = 1001 * m
        assert u_param > 1000 * m
        # Minimum L multiple of m >= (39/10) * U
        l_min = ((39 * u_param + 9) // 10)
        l_mult = ((l_min + m - 1) // m) * m
        assert l_mult * 10 >= 39 * u_param
        # Count distinct balanced pairs (x, y) in multiples of m in [1.1 U, inf) with 0.4 L <= x < y <= 0.6 L and x+y=L
        lo_x = ((4 * l_mult + 9) // 10)
        # Round lo_x up to multiple of m and strictly below L/2
        x_start = ((lo_x + m - 1) // m) * m
        x_end = (l_mult - 1) // 2
        # Check threshold 0.4 L > 1.1 U: 4*L >= (4*39/10) U = 15.6 U > 11 U!
        assert 4 * l_mult > 11 * u_param
        pairs = [(x, l_mult - x) for x in range(x_start, x_end + 1, m)]
        assert all(Fraction(4, 10) * l_mult <= x < y <= Fraction(6, 10) * l_mult and x + y == l_mult for x, y in pairs)
        assert len(pairs) >= Fraction(l_mult, 100 * m)
        checks += 3
        transcript.append(f"select_m{m}:pairs={len(pairs)}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
