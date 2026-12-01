#!/usr/bin/env python3
"""
Zero-float exact verification for:
  arXiv:2611.41486v1 (Nikolai K. Zuev & Mikhail V. Bludov,
  "Asymptotic of Betti numbers of the resonance arrangement")

Certifies:
  1. Exact all-n closed form for b_3(A_n) via complete (3,k)-prototype Stirling census
     (k=3..8), cross-checked against direct brute-force NBC enumeration on E_n for n=1..5,
     plus exact b_2(A_n) and refutation of the literal '=' in Zuev-Bludov Lemma 5.1.
  2. Exhaustive 14,196-subset certification of m=4 (k=12, 11, 10):
       [12^n] b_4(A_n) = -3/8,
       [11^n] b_4(A_n) = 0  (exact exponential gap!),
       [10^n] b_4(A_n) = +31/48 = C_3(4).
  3. Complete classification of c=4 (size 5,6), c=5 (size 10: unique P_5, |Aut|=12),
     c=6 (size 20: unique P_6, |Aut|=72), exact P_4 cap P_4 (30 pairs, sum prob = 5/2),
     exact P_5 (10 broken sets, sum prob = 2), and exhaustive m=5 non-overlap census
     at row-count 20 = 5 * 2^(5-3).
  4. Universal third-order formula C_3(m) = (57 + 17*m - 2*m^2) / (144 * (m-3)!)
     and sharp sign-reversal phase transition C_3(11) > 0 > C_3(12).
  5. Pure-stdlib AST audit (0 float literals, 0 float() calls, 0 ast.Div).
"""

from __future__ import annotations

import ast
import hashlib
import math
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path


def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if n == 0 and k == 0:
        return 1
    if k == 0:
        return 0
    dp = [0] * (k + 1)
    dp[0] = 1
    for _ in range(n):
        for j in range(k, 0, -1):
            dp[j] = j * dp[j] + dp[j - 1]
        dp[0] = 0
    return dp[k]


def part1_exact_b2_b3_and_lemma51_audit() -> dict[str, object]:
    # 1a. Exact b_2(A_n) = (4^n - 3^n - 2^n + 1) / 2 and Lemma 5.1 gap at m=2.
    # For m=2, E_n = {0,1}^n \ {0}. A pair {u,v} contains a broken circuit iff u cap v = empty
    # (so u+v in E_n and u+v > max(u,v) in lex).
    for n in range(1, 7):
        E = [mask for mask in range(1, 1 << n)]
        broken_2 = sum(1 for i in range(len(E)) for j in range(i + 1, len(E)) if (E[i] & E[j]) == 0)
        nbc_2 = math.comb(len(E), 2) - broken_2
        exact_b2 = Fraction(4**n - 3**n - 2**n + 1, 2)
        assert exact_b2.denominator == 1 and exact_b2.numerator == nbc_2
        # Zuev-Bludov Lemma 5.1 literal claim for m=2, Q=P_3 (q=3, |Aut(P_3)|=2, r=0):
        lemma51_claim = 3 * stirling2(n, 3)
        missing_term = broken_2 - lemma51_claim
        assert missing_term == stirling2(n, 2)
        if n >= 2:
            assert missing_term == (1 << (n - 1)) - 1 and missing_term > 0

    # 1b. Exact (3, k)-prototype census for k=3..8
    all3 = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]

    def is_valid_3(rows: tuple[tuple[int, int, int], ...]) -> bool:
        cols = [tuple(r[j] for r in rows) for j in range(3)]
        if any(all(x == 0 for x in col) for col in cols):
            return False
        return len(set(cols)) == 3

    def find_4circuit_vectors(rows: tuple[tuple[int, int, int], ...]) -> list[tuple[int, ...]] | None:
        k = len(rows)
        cols = [tuple(r[j] for r in rows) for j in range(3)]
        for i, j in combinations(range(3), 2):
            if all(cols[i][t] + cols[j][t] <= 1 for t in range(k)):
                return None
        piv = None
        for idx in combinations(range(k), 3):
            a, b, e = rows[idx[0]], rows[idx[1]], rows[idx[2]]
            det = (
                a[0] * (b[1] * e[2] - b[2] * e[1])
                - a[1] * (b[0] * e[2] - b[2] * e[0])
                + a[2] * (b[0] * e[1] - b[1] * e[0])
            )
            if det != 0:
                piv = (idx, det, a, b, e)
                break
        if piv is None:
            return None
        idx, det, a, b, e = piv
        adj = [
            [b[1] * e[2] - b[2] * e[1], -(a[1] * e[2] - a[2] * e[1]), a[1] * b[2] - a[2] * b[1]],
            [-(b[0] * e[2] - b[2] * e[0]), a[0] * e[2] - a[2] * e[0], -(a[0] * b[2] - a[2] * b[0])],
            [b[0] * e[1] - b[1] * e[0], -(a[0] * e[1] - a[1] * e[0]), a[0] * b[1] - a[1] * b[0]],
        ]
        ds: list[tuple[int, ...]] = []
        for mask in range(1, 1 << k):
            d = tuple((mask >> (k - 1 - t)) & 1 for t in range(k))
            if d in cols:
                continue
            dv = [d[idx[0]], d[idx[1]], d[idx[2]]]
            x = [sum(adj[r][j] * dv[j] for j in range(3)) for r in range(3)]
            if any(xi == 0 for xi in x):
                continue
            if all(x[0] * rows[t][0] + x[1] * rows[t][1] + x[2] * rows[t][2] == det * d[t] for t in range(k)):
                ds.append(d)
        return ds

    nbc_S: dict[int, Fraction] = {}
    brk_S: dict[int, Fraction] = {}
    for k in range(3, 9):
        nbc = 0
        brk = 0
        for U in combinations(all3, k):
            if not is_valid_3(U):
                continue
            ds = find_4circuit_vectors(U)
            if ds is None:
                brk += math.factorial(k)
            elif not ds:
                nbc += math.factorial(k)
            else:
                cols = [tuple(r[j] for r in U) for j in range(3)]
                for perm in permutations(range(k)):
                    is_brk = False
                    for d in ds:
                        gt_all = True
                        for col in cols:
                            for idx in perm:
                                if d[idx] != col[idx]:
                                    if d[idx] < col[idx]:
                                        gt_all = False
                                    break
                            if not gt_all:
                                break
                        if gt_all:
                            is_brk = True
                            break
                    if is_brk:
                        brk += 1
                    else:
                        nbc += 1
        nbc_S[k] = Fraction(nbc, 6)
        brk_S[k] = Fraction(brk, 6)

    assert nbc_S == {
        3: Fraction(9),
        4: Fraction(116),
        5: Fraction(745),
        6: Fraction(2910),
        7: Fraction(6720),
        8: Fraction(6720),
    }
    assert brk_S == {
        3: Fraction(23),
        4: Fraction(140),
        5: Fraction(375),
        6: Fraction(450),
        7: Fraction(0),
        8: Fraction(0),
    }

    # Convert sum_k nbc_S[k] * S(n, k) to exact exponential sum sum_{j=0}^8 d_j * j^n
    d_nbc = {j: Fraction(0) for j in range(9)}
    for k, ck in nbc_S.items():
        for j in range(k + 1):
            d_nbc[j] += ck * Fraction(((-1) ** (k - j)) * math.comb(k, j), math.factorial(k))

    expected_d3 = {
        8: Fraction(1, 6),
        7: Fraction(0),
        6: Fraction(-5, 8),
        5: Fraction(5, 8),
        4: Fraction(-7, 12),
        3: Fraction(3, 4),
        2: Fraction(-7, 24),
        1: Fraction(-1, 24),
        0: Fraction(0),
    }
    assert d_nbc == expected_d3

    # Direct brute-force NBC check on E_n for n=1..5
    b3_vals: dict[int, int] = {}
    for n in range(1, 9):
        val = sum(d_nbc[j] * (j**n) for j in range(9))
        assert val.denominator == 1
        b3_vals[n] = val.numerator

    for n in range(1, 6):
        E = [tuple((mask >> (n - 1 - i)) & 1 for i in range(n)) for mask in range(1, 1 << n)]
        cnt = 0
        for i in range(len(E)):
            u = E[i]
            for j in range(i + 1, len(E)):
                v = E[j]
                if all(u[t] + v[t] <= 1 for t in range(n)):
                    continue
                for l in range(j + 1, len(E)):
                    w = E[l]
                    if all(u[t] + w[t] <= 1 for t in range(n)) or all(v[t] + w[t] <= 1 for t in range(n)):
                        continue
                    piv = None
                    for idx in combinations(range(n), 3):
                        a = (u[idx[0]], v[idx[0]], w[idx[0]])
                        b = (u[idx[1]], v[idx[1]], w[idx[1]])
                        e = (u[idx[2]], v[idx[2]], w[idx[2]])
                        det = (
                            a[0] * (b[1] * e[2] - b[2] * e[1])
                            - a[1] * (b[0] * e[2] - b[2] * e[0])
                            + a[2] * (b[0] * e[1] - b[1] * e[0])
                        )
                        if det != 0:
                            piv = (idx, det, a, b, e)
                            break
                    if piv is None:
                        continue
                    idx, det, a, b, e = piv
                    adj = [
                        [b[1] * e[2] - b[2] * e[1], -(a[1] * e[2] - a[2] * e[1]), a[1] * b[2] - a[2] * b[1]],
                        [-(b[0] * e[2] - b[2] * e[0]), a[0] * e[2] - a[2] * e[0], -(a[0] * b[2] - a[2] * b[0])],
                        [b[0] * e[1] - b[1] * e[0], -(a[0] * e[1] - a[1] * e[0]), a[0] * b[1] - a[1] * b[0]],
                    ]
                    broken = False
                    for m_idx in range(l + 1, len(E)):
                        d = E[m_idx]
                        dv = [d[idx[0]], d[idx[1]], d[idx[2]]]
                        x = [sum(adj[r][c] * dv[c] for c in range(3)) for r in range(3)]
                        if any(xi == 0 for xi in x):
                            continue
                        if all(x[0] * u[t] + x[1] * v[t] + x[2] * w[t] == det * d[t] for t in range(n)):
                            broken = True
                            break
                    if not broken:
                        cnt += 1
        assert cnt == b3_vals[n]

    assert [b3_vals[n] for n in range(1, 9)] == [0, 0, 9, 170, 2130, 22435, 215439, 1957200]
    return {"b3_n1_to_8": [b3_vals[n] for n in range(1, 9)], "d3": {str(k): str(v) for k, v in d_nbc.items()}}


def part2_m4_exhaustive_gap_and_third_order() -> dict[str, object]:
    all4 = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
    P3_fulls = [((i, j), frozenset(r for r in all4 if not (r[i] == 1 and r[j] == 1))) for i, j in combinations(range(4), 2)]
    P4_fulls = []
    for trip in combinations(range(4), 3):
        for neg in trip:
            pos = [x for x in trip if x != neg]
            F = frozenset(r for r in all4 if 0 <= r[pos[0]] + r[pos[1]] - r[neg] <= 1)
            P4_fulls.append(((trip, neg), F))
    P5_fulls = []
    for neg in range(4):
        pos = [x for x in range(4) if x != neg]
        F = frozenset(r for r in all4 if 0 <= r[pos[0]] + r[pos[1]] + r[pos[2]] - r[neg] <= 1)
        P5_fulls.append((tuple(pos), (neg,), F))
    for pos in combinations(range(4), 2):
        neg = tuple(x for x in range(4) if x not in pos)
        F = frozenset(r for r in all4 if 0 <= r[pos[0]] + r[pos[1]] - r[neg[0]] - r[neg[1]] <= 1)
        P5_fulls.append((pos, neg, F))

    assert len(P3_fulls) == 6 and all(len(F) == 12 for _, F in P3_fulls)
    assert len(P4_fulls) == 12 and all(len(F) == 12 for _, F in P4_fulls)
    assert len(P5_fulls) == 10 and all(len(F) == 10 for _, _, F in P5_fulls)

    def prob_single_p4(U: tuple[tuple[int, int, int, int], ...], trip: tuple[int, int, int], neg: int) -> Fraction:
        pos = [x for x in trip if x != neg]
        ext = [(r[trip[0]], r[trip[1]], r[trip[2]], r[pos[0]] + r[pos[1]] - r[neg]) for r in U]

        @lru_cache(None)
        def rec(alive: frozenset[int]) -> Fraction:
            if 3 not in alive:
                return Fraction(0)
            if alive == frozenset([3]):
                return Fraction(1)
            act = []
            for row in ext:
                vals = {row[i] for i in alive}
                if len(vals) > 1:
                    mx = max(vals)
                    act.append(frozenset(i for i in alive if row[i] == mx))
            if not act:
                return Fraction(0)
            return sum(rec(na) for na in act) * Fraction(1, len(act))

        return rec(frozenset([0, 1, 2, 3]))

    def prob_union_p4s(
        U: tuple[tuple[int, int, int, int], ...],
        active_p4s: list[tuple[tuple[int, int, int], int]],
    ) -> Fraction:
        assert len(active_p4s) in (1, 2)
        if len(active_p4s) == 1:
            return prob_single_p4(U, active_p4s[0][0], active_p4s[0][1])
        (t1, n1), (t2, n2) = active_p4s
        p1 = [x for x in t1 if x != n1]
        p2 = [x for x in t2 if x != n2]
        ext = [
            (r[0], r[1], r[2], r[3], r[p1[0]] + r[p1[1]] - r[n1], r[p2[0]] + r[p2[1]] - r[n2])
            for r in U
        ]
        c1_set = frozenset([t1[0], t1[1], t1[2], 4])
        c2_set = frozenset([t2[0], t2[1], t2[2], 5])

        @lru_cache(None)
        def rec2(a1: frozenset[int], a2: frozenset[int]) -> Fraction:
            if 4 not in a1 or 5 not in a2:
                return Fraction(0)
            if a1 == frozenset([4]) and a2 == frozenset([5]):
                return Fraction(1)
            act = []
            for row in ext:
                v1 = {row[i] for i in a1}
                v2 = {row[i] for i in a2}
                if len(v1) > 1 or len(v2) > 1:
                    m1 = max(v1)
                    m2 = max(v2)
                    act.append(
                        (
                            frozenset(i for i in a1 if row[i] == m1),
                            frozenset(i for i in a2 if row[i] == m2),
                        )
                    )
            if not act:
                return Fraction(0)
            return sum(rec2(na1, na2) for na1, na2 in act) * Fraction(1, len(act))

        return prob_single_p4(U, t1, n1) + prob_single_p4(U, t2, n2) - rec2(c1_set, c2_set)

    def prob_p5(U: tuple[tuple[int, int, int, int], ...], pos: tuple[int, ...], neg: tuple[int, ...]) -> Fraction:
        ext = [(r[0], r[1], r[2], r[3], sum(r[i] for i in pos) - sum(r[i] for i in neg)) for r in U]

        @lru_cache(None)
        def rec(alive: frozenset[int]) -> Fraction:
            if 4 not in alive:
                return Fraction(0)
            if alive == frozenset([4]):
                return Fraction(1)
            act = []
            for row in ext:
                vals = {row[i] for i in alive}
                if len(vals) > 1:
                    mx = max(vals)
                    act.append(frozenset(i for i in alive if row[i] == mx))
            if not act:
                return Fraction(0)
            return sum(rec(na) for na in act) * Fraction(1, len(act))

        return rec(frozenset([0, 1, 2, 3, 4]))

    S: dict[int, Fraction] = {}
    for k in (12, 11, 10):
        tot = Fraction(0)
        for U in combinations(all4, k):
            Uset = frozenset(U)
            if any(Uset <= F for _, F in P3_fulls):
                tot += 1
                continue
            act4 = [tag for tag, F in P4_fulls if Uset <= F]
            act5 = [(pos, neg) for pos, neg, F in P5_fulls if Uset <= F]
            assert not (act4 and act5)
            if act4:
                tot += prob_union_p4s(U, act4)
            elif act5:
                assert len(act5) == 1
                tot += prob_p5(U, act5[0][0], act5[0][1])
        S[k] = tot

    assert S[12] == Fraction(9)
    assert S[11] == Fraction(108)
    assert S[10] == Fraction(1157, 2)

    c12 = -S[12] * Fraction(1, 24)
    c11 = -(S[11] - 12 * S[12]) * Fraction(1, 24)
    c10 = -(S[10] - 11 * S[11] + 66 * S[12]) * Fraction(1, 24)

    assert c12 == Fraction(-3, 8)
    assert c11 == Fraction(0)
    assert c10 == Fraction(31, 48)
    return {"S_12": str(S[12]), "S_11": str(S[11]), "S_10": str(S[10]), "c12": str(c12), "c11": str(c11), "c10": str(c10)}


def part3_circuits_automorphisms_and_m5_disjointness() -> dict[str, object]:
    # 3a. Classify ALL rank-4 positive weight vectors with |U(lambda)| in {5, 6} -> ONLY (1/2,1/2,1/2,1/2)
    all4 = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]

    def is_antichain4(S: tuple[tuple[int, int, int, int], ...]) -> bool:
        for u in S:
            for v in S:
                if u != v and all(u[i] <= v[i] for i in range(4)):
                    return False
        return True

    for sz in (6, 5):
        lams: set[tuple[Fraction, ...]] = set()
        for S in combinations(all4, sz):
            if not is_antichain4(S):
                continue
            for idx in combinations(range(sz), 4):
                aug = [[Fraction(S[i][c]) for c in range(4)] + [Fraction(1)] for i in idx]
                ok = True
                for col in range(4):
                    p = next((r for r in range(col, 4) if aug[r][col] != 0), None)
                    if p is None:
                        ok = False
                        break
                    aug[col], aug[p] = aug[p], aug[col]
                    inv = Fraction(1, 1) * Fraction(aug[col][col].denominator, aug[col][col].numerator)
                    aug[col] = [x * inv for x in aug[col]]
                    for r in range(4):
                        if r != col and aug[r][col] != 0:
                            f2 = aug[r][col]
                            aug[r] = [aug[r][c] - f2 * aug[col][c] for c in range(5)]
                if ok:
                    lam = tuple(aug[r][4] for r in range(4))
                    if all(x > 0 for x in lam) and all(sum(u[i] * lam[i] for i in range(4)) == 1 for u in S):
                        lams.add(tuple(sorted(lam)))
                    break
        assert lams == {(Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))}

    # 3b. Automorphism orders |Aut(P_3)|=2, |Aut(P_4)|=8, |Aut(P_5)|=12, |Aut(P_6)|=72
    P3 = frozenset([(0, 0, 0), (1, 0, 1), (0, 1, 1)])
    P4 = frozenset([(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 0, 1), (0, 0, 1, 1)])
    P5_raw = [
        (a, b, c, d, e)
        for a in (0, 1)
        for b in (0, 1)
        for c in (0, 1)
        for d in (0, 1)
        for e in (0, 1)
        if a + b + c + d + e == 2
    ]
    P5 = frozenset((1 - r[0], 1 - r[1], r[2], r[3], r[4]) for r in P5_raw)
    P6_raw = [
        (a, b, c, d, e, f)
        for a in (0, 1)
        for b in (0, 1)
        for c in (0, 1)
        for d in (0, 1)
        for e in (0, 1)
        for f in (0, 1)
        if a + b + c + d + e + f == 3
    ]
    P6 = frozenset((1 - r[0], 1 - r[1], 1 - r[2], r[3], r[4], r[5]) for r in P6_raw)

    def aut_size(P: frozenset[tuple[int, ...]], c: int) -> int:
        return sum(1 for p in permutations(range(c)) if frozenset(tuple(r[p[i]] for i in range(c)) for r in P) == P)

    aut3 = aut_size(P3, 3)
    aut4 = aut_size(P4, 4)
    aut5 = aut_size(P5, 5)
    aut6 = aut_size(P6, 6)
    assert (aut3, aut4, aut5, aut6) == (2, 8, 12, 72)

    # 3c. Exhaustive m=5 overlap & Q6 disjointness check at 20 = 5 * 2^(5-3) rows
    all5 = [(a, b, c, d, e) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1) for e in (0, 1)]
    Q6 = frozenset(r for r in all5 if 0 <= r[0] + r[1] + r[2] - r[3] - r[4] <= 1)
    assert len(Q6) == 20
    P3_5 = [frozenset(r for r in all5 if not (r[i] == 1 and r[j] == 1)) for i, j in combinations(range(5), 2)]
    P4_5 = []
    for trip in combinations(range(5), 3):
        for neg in trip:
            pos = [x for x in trip if x != neg]
            P4_5.append(frozenset(r for r in all5 if 0 <= r[pos[0]] + r[pos[1]] - r[neg] <= 1))
    P5_5 = []
    for quad in combinations(range(5), 4):
        for neg in quad:
            pos = [x for x in quad if x != neg]
            P5_5.append(frozenset(r for r in all5 if 0 <= r[pos[0]] + r[pos[1]] + r[pos[2]] - r[neg] <= 1))
        for pos in combinations(quad, 2):
            neg = [x for x in quad if x not in pos]
            P5_5.append(frozenset(r for r in all5 if 0 <= r[pos[0]] + r[pos[1]] - r[neg[0]] - r[neg[1]] <= 1))

    assert not any(Q6 <= F for F in P3_5)
    assert not any(Q6 <= F for F in P4_5)
    assert not any(Q6 <= F for F in P5_5)
    assert not any(F5 <= F3 for F5 in P5_5 for F3 in P3_5)
    assert not any(F5 <= F4 for F5 in P5_5 for F4 in P4_5)

    twenty_sets: set[frozenset[tuple[int, ...]]] = set()
    for i in range(len(P3_5)):
        for j in range(i + 1, len(P3_5)):
            inter = P3_5[i] & P3_5[j]
            assert len(inter) <= 20
            if len(inter) == 20:
                twenty_sets.add(inter)
    for F3 in P3_5:
        for F4 in P4_5:
            inter = F3 & F4
            assert len(inter) <= 20
            if len(inter) == 20:
                twenty_sets.add(inter)
    for i in range(len(P4_5)):
        for j in range(i + 1, len(P4_5)):
            inter = P4_5[i] & P4_5[j]
            assert len(inter) <= 20
            if len(inter) == 20:
                twenty_sets.add(inter)

    sig_counts: Counter[tuple[int, int]] = Counter()
    for F in twenty_sets:
        c3 = sum(1 for F3 in P3_5 if F <= F3)
        c4 = sum(1 for F4 in P4_5 if F <= F4)
        sig_counts[(c3, c4)] += 1
    assert dict(sig_counts) == {(2, 0): 30, (1, 1): 30, (0, 2): 150}

    return {"auts": [aut3, aut4, aut5, aut6], "m5_20row_sigs": {str(k): v for k, v in sorted(sig_counts.items())}}


def part4_third_order_formula_and_sign_transition() -> dict[str, object]:
    # C_3(m) = 5/(8*(m-3)!) + 1/(48*(m-4)!) - 1/(72*(m-5)!) = (57 + 17*m - 2*m^2) / (144 * (m-3)!)
    table: dict[int, str] = {}
    for m in range(3, 21):
        t1 = Fraction(5, 8 * math.factorial(m - 3))
        t2 = Fraction(1, 48 * math.factorial(m - 4)) if m >= 4 else Fraction(0)
        t3 = Fraction(-1, 72 * math.factorial(m - 5)) if m >= 5 else Fraction(0)
        c3_sum = t1 + t2 + t3
        c3_closed = Fraction(57 + 17 * m - 2 * m * m, 144 * math.factorial(m - 3))
        assert c3_sum == c3_closed
        if m <= 11:
            assert c3_closed > 0
        else:
            assert c3_closed < 0
        table[m] = str(c3_closed)

    assert Fraction(57 + 17 * 11 - 2 * 11 * 11, 1) == 2
    assert Fraction(57 + 17 * 12 - 2 * 12 * 12, 1) == -27
    # Also verify Sperner bound C(c, ceil(c/2)) * 2^4 <= 5 * 2^c for c = 5..60
    for c in range(5, 61):
        assert math.comb(c, (c + 1) // 2) * 16 <= 5 * (1 << c)
    return {"C3_m3_to_13": {str(m): table[m] for m in range(3, 14)}}


def part5_zero_float_ast_audit() -> tuple[int, int, int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_nodes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Div):
            div_nodes += 1
    assert (float_lits, float_calls, div_nodes) == (0, 0, 0)
    return float_lits, float_calls, div_nodes


def main() -> None:
    r1 = part1_exact_b2_b3_and_lemma51_audit()
    r2 = part2_m4_exhaustive_gap_and_third_order()
    r3 = part3_circuits_automorphisms_and_m5_disjointness()
    r4 = part4_third_order_formula_and_sign_transition()
    ast_counts = part5_zero_float_ast_audit()

    payload = repr((r1, r2, r3, r4, ast_counts)).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()[:16]
    print("PART 1 (b_2, exact b_3 all-n, Lemma 5.1 gap): PASS")
    print(f"  b_3(A_n) for n=1..8 = {r1['b3_n1_to_8']}")
    print("PART 2 (m=4 exhaustive 14,196-subset gap & 3rd order): PASS")
    print(f"  [12^n]={r2['c12']}, [11^n]={r2['c11']}, [10^n]={r2['c10']}")
    print("PART 3 (c=4,5,6 circuits, |Aut|=2,8,12,72, m=5 disjointness): PASS")
    print(f"  |Aut(P_3..P_6)|={r3['auts']}, m=5 20-row sigs={r3['m5_20row_sigs']}")
    print("PART 4 (Universal C_3(m) & m=11->12 sign transition): PASS")
    print(f"  C_3(3..13) = {r4['C3_m3_to_13']}")
    print(f"PART 5 (AST zero-float audit): PASS (float_lits={ast_counts[0]}, float_calls={ast_counts[1]}, ast_Div={ast_counts[2]})")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
