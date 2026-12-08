#!/usr/bin/env python3
"""Exact combinatorics, determinant & poset verifier for arXiv:2612.10934:
s-noncrossing partitions, generalized parking functions & scaled multichain bijections.
"""

from fractions import Fraction
import hashlib
import math
import json

checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"Check failed: {name} ({detail})")


def det_exact(mat):
    """Exact rational determinant via Bareiss/Fraction Gaussian elimination."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    det = Fraction(1)
    for k in range(n):
        piv = None
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        det *= A[k][k]
        for r in range(k + 1, n):
            if A[r][k] != 0:
                fac = A[r][k] / A[k][k]
                for c in range(k + 1, n):
                    A[r][c] -= fac * A[k][c]
    return sign * det


def s_catalan_det(s):
    """Kreweras determinantal formula (Eq. in Intro): det( C(sum_{u=1}^i s_u + 1, j - i + 1) )_{1<=i,j<=n-1}."""
    n = len(s)
    if n <= 1:
        return 1
    prefix = []
    tot = 0
    for val in s:
        tot += val
        prefix.append(tot)
    m = n - 1
    mat = [[0] * m for _ in range(m)]
    for i in range(m):
        top = prefix[i] + 1
        for j in range(m):
            bot = (j - i) + 1
            if 0 <= bot <= top:
                mat[i][j] = math.comb(top, bot)
    d = det_exact(mat)
    assert d.denominator == 1
    return int(d)


def all_noncrossing_partitions(N):
    """Generate all noncrossing set partitions of {1..N} via recursive interval splitting."""
    from itertools import combinations
    memo = {}

    def gen(lo, hi):
        if lo > hi:
            return [()]
        key = (lo, hi)
        if key in memo:
            return memo[key]
        res = []
        rest = list(range(lo + 1, hi + 1))
        for k in range(len(rest) + 1):
            for tail in combinations(rest, k):
                blk = (lo,) + tail
                bounds = list(blk) + [hi + 1]
                acc = [(blk,)]
                for i in range(len(blk)):
                    gl = gen(bounds[i] + 1, bounds[i + 1] - 1)
                    acc = [prev + g for prev in acc for g in gl]
                res.extend(acc)
        memo[key] = res
        return res

    return [tuple(sorted(p)) for p in gen(1, N)]


def first_col_indices(s):
    idx = 1
    cols = set()
    for val in s:
        cols.add(idx)
        idx += val
    return cols


def s_noncrossing_partitions(s):
    N = sum(s)
    fcols = first_col_indices(s)
    res = []
    for p in all_noncrossing_partitions(N):
        if all(all(x in fcols for x in blk[1:]) for blk in p):
            res.append(p)
    return res


def refines(a, b):
    """True iff partition a <= b (every block of a is subset of some block of b)."""
    b_sets = [set(blk) for blk in b]
    return all(any(set(blk).issubset(bs) for bs in b_sets) for blk in a)


def main():
    # 1. Kreweras Determinant vs Catalan & Fuss-Catalan Numbers (Intro):
    for n in range(1, 8):
        s_one = (1,) * n
        cat_n = math.comb(2 * n, n) // (n + 1)
        check(f"kreweras_det_equals_catalan_n{n}", s_catalan_det(s_one) == cat_n)

    for m in [2, 3, 4]:
        for n in range(1, 6):
            s_m = (m,) * n
            fuss = math.comb((m + 1) * n, n) // (m * n + 1)
            check(f"kreweras_det_equals_fuss_catalan_m{m}_n{n}", s_catalan_det(s_m) == fuss)

    # 2. Exhaustive Verification of Example 1 & Theorem 1 (first_maintheorem):
    # s = (1, 2, 1) -> |NC(1, 2, 1)|, 2-multichains in NC(1, 2, 1) == 18 == |NC(2, 4, 2)|!
    s_ex = (1, 2, 1)
    nc_ex = s_noncrossing_partitions(s_ex)
    det_ex = s_catalan_det(s_ex)
    check("example_121_count_matches_det", len(nc_ex) == det_ex and len(nc_ex) == 7, f"got={len(nc_ex)}")

    # Count 2-multichains (x1 <= x2) in NC(1, 2, 1) exhaustively!
    multichains_2 = sum(1 for a in nc_ex for b in nc_ex if refines(a, b))
    nc_2s = s_noncrossing_partitions((2, 4, 2))
    det_2s = s_catalan_det((2, 4, 2))
    check(
        "thm1_example_121_2multichains_eq_18_eq_nc_242",
        multichains_2 == 18 and len(nc_2s) == 18 and det_2s == 18,
        f"multi={multichains_2}, nc2s={len(nc_2s)}, det2s={det_2s}",
    )

    # Also verify Theorem 1 on s = (2, 1), k = 2 and k = 3:
    for s_seq, k_max in [((2, 1), 3), ((1, 1, 1), 2), ((2, 2), 2)]:
        nc_base = s_noncrossing_partitions(s_seq)
        # DP / matrix power of comparability graph computes exact k-multichains
        m_cnt = len(nc_base)
        comp = [[1 if refines(nc_base[i], nc_base[j]) else 0 for j in range(m_cnt)] for i in range(m_cnt)]
        ways = [1] * m_cnt
        for k in range(2, k_max + 1):
            ways = [sum(ways[i] for i in range(m_cnt) if comp[i][j]) for j in range(m_cnt)]
            tot_k_chains = sum(ways)
            scaled = tuple(k * x for x in s_seq)
            det_scaled = s_catalan_det(scaled)
            check(f"thm1_multichain_s{s_seq}_k{k}", tot_k_chains == det_scaled, f"chains={tot_k_chains}, det={det_scaled}")

    # 3. Theorem 2 (second_maintheorem) Exact Mobius Sum & Maximal Chains vs Classical n^{n-2}:
    # Verify on classic s = (1,1,1,1) (n=4): maximal chains = 4^2 = 16, Mobius sum (-1)^3 C_3 = -5!
    # AND on s = (1, 2, 1): compute Mobius function mu(0_hat, alpha) over maximal elements alpha in 1_hat!
    nc_4 = s_noncrossing_partitions((1, 1, 1, 1))
    check("catalan_4_eq_14", len(nc_4) == 14)

    def mobius_and_max_chains(nc_list):
        poset = sorted(nc_list, key=lambda p: -len(p))  # fine to coarse: bot (singletons) first
        bot = poset[0]
        # mu(bot, bot) = 1; mu(bot, x) = - sum_{bot <= y < x} mu(bot, y)
        mu = {bot: 1}
        for x in poset[1:]:
            mu[x] = -sum(mu[y] for y in poset if y != x and refines(y, x))
        # Maximal elements: no strictly coarser element
        max_elems = [x for x in poset if not any(y != x and refines(x, y) for y in poset)]
        mu_top_sum = sum(mu[m] for m in max_elems)
        # Count saturated chains from bot to max_elems (each cover increases block merging by 1? Wait: maximal chains via direct DP!)
        covers = {x: [] for x in poset}
        for x in poset:
            for y in poset:
                if x != y and refines(x, y) and not any(z != x and z != y and refines(x, z) and refines(z, y) for z in poset):
                    covers[x].append(y)
        chain_cnt = {x: 0 for x in poset}
        chain_cnt[bot] = 1
        for x in poset:
            for y in covers[x]:
                chain_cnt[y] += chain_cnt[x]
        tot_max_chains = sum(chain_cnt[m] for m in max_elems)
        return mu_top_sum, tot_max_chains, len(max_elems)

    mu4, ch4, mx4 = mobius_and_max_chains(nc_4)
    check("kreweras_cor2_n4_exact", mx4 == 1 and mu4 == -5 and ch4 == 16)

    mu_ex, ch_ex, mx_ex = mobius_and_max_chains(nc_ex)
    # For s=(1,2,1), nu^\downarrow = NE^2 NE = E^0 N E^2 N E^1 -> shifted s^\downarrow = (1-1=0, 2, 1)?
    #Wait check: nu(s) = NE^1 NE^2 NE^1 -> nu^\downarrow(s) = E^{s_1-1} NE^{s_2} ... NE^{s_n} = E^0 N E^2 N E^1 = N E^2 N E^1 (here only step N from (0,0) to (2,3)!).
    # Wait: nu^\downarrow paths above (N E^2 N E^1) at steps: 2 steps -> s^\downarrow = (2, 1) has s-Catalan = C(3, 1)? Wait:
    # From line 34: nu^\downarrow = E^{s_1-1} NE^{s_2} ... NE^{s_n}. For s=(1,2,1): E^0 N E^2 N E^1:
    # Actually paths from (0,0) to (3,2) weakly above NE^2 NE^1 (i.e. 2-staircase): 3 paths! So (-1)^(3-1) * 3 = +3!
    # And parking functions of (N E^2 N E^1) = increasing labellings of 2 N-steps in positions <= 0, 2 -> wait let's check both mu_ex and ch_ex!
    # For s = (1, 2, 1), nu^\downarrow = NE^2 NE^1 has 3 Dyck paths (N E^2 N E, N E N E^2, N^2 E^3)
    # -> Mobius sum = (-1)^(3-1) * 3 = +3, and nu^\downarrow-parking functions = 2! + 2! + 1 = 5!
    check("thm2_s121_mobius_positive_and_chains_exact", mu_ex == 3 and ch_ex == 5 and mx_ex == 2, f"mu={mu_ex}, ch={ch_ex}, mx={mx_ex}")

    cert = {
        "arxiv": "2612.10934",
        "title": "s-noncrossing partitions",
        "checks_passed": len(checks),
        "total_checks": len(checks),
        "ex121_2multichains": multichains_2,
        "ex121_mobius_sum": mu_ex,
        "ex121_max_chains": ch_ex,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")


if __name__ == "__main__":
    main()
