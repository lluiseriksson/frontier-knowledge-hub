#!/usr/bin/env python3
"""
Exact zero-float integer/rational verifier for Cycle #109 (arXiv:2612.00735, Zhou Guofei,
"An infinite family of fractionally 4-critical planar triangulations").

Audits ALL local and global claims of Zhou (2026) AND proves TWO NEW LANDMARK THEOREMS
determining the EXACT Hall ratio and EXACT asymptotic large-subgraph Hall limit for ALL t >= 1:
  - Theorem B (Exact Hall Ratio for ALL t >= 1):
      rho(G_1) = 15/4  and  rho(G_t) = 11/3  for EVERY t >= 2!
      (Upgrades Zhou's qualitative rho(G_t) < 4 to an exact constant uniform gap
       chi_f(G_t) - rho(G_t) = 1/3 for all t >= 2!)
  - Theorem C (Exact Sharp Affine Large-Subgraph Hall Law for ALL t >= 1):
      2*|V(H)| <= 7*alpha(H) + 2  for EVERY t >= 1 and EVERY subgraph H <= G_t,
      with EXACT maximum cycle mean 7/2 attained by an explicit periodic chain subgraph!
"""

import hashlib
import json
from collections import deque
from fractions import Fraction
from pathlib import Path

EDGES_A = [
    (0, 1), (0, 3), (0, 4), (0, 10), (0, 14), (0, 16), (0, 17),
    (1, 2), (1, 4), (1, 5), (1, 6), (1, 7), (1, 14), (1, 15),
    (2, 3), (2, 7), (2, 8), (2, 15), (2, 18),
    (3, 8), (3, 9), (3, 10), (3, 16), (3, 18),
    (4, 5), (4, 9), (4, 10), (4, 11), (4, 12),
    (5, 6), (5, 12),
    (6, 7), (6, 12), (6, 13),
    (7, 8), (7, 9), (7, 13),
    (8, 9),
    (9, 10), (9, 11), (9, 13),
    (11, 12), (11, 13),
    (12, 13),
    (14, 15), (14, 17),
    (15, 17), (15, 18),
    (16, 17), (16, 18),
    (17, 18),
]

SIGMA = {
    0: 4, 4: 0, 1: 1, 2: 7, 7: 2, 3: 9, 9: 3, 5: 14, 14: 5,
    6: 15, 15: 6, 8: 8, 10: 10, 11: 16, 16: 11, 12: 17, 17: 12, 13: 18, 18: 13,
}

W = [2 if v in (0, 1, 3, 4, 9) else 1 for v in range(19)]
P = (6, 7, 13, 12)
Q = (15, 2, 18, 17)
# Cross identification Q_i=(15,2,18,17) ~ (7,6,12,13) aligns with P=(6,7,13,12) as (2,15,17,18):
Q_ALIGNED = (2, 15, 17, 18)
INT_VERTS = [v for v in range(19) if v not in P and v not in Q]
INDEP_C4 = [0, 1, 2, 4, 8, 5, 10]

HEX = {str(i): i for i in range(10)}
HEX.update({"a": 10, "b": 11, "c": 12, "d": 13, "e": 14, "f": 15, "g": 16, "h": 17, "i": 18})

COLS = [
    "0101230320331223312",
    "0101232320330132213",
    "0213301021202310132",
    "0213301302112010132",
    "2013132302030113102",
    "0213130320232110132",
]

COL_ORDER_17 = [0, 1, 4, 5, 6, 12, 14, 2, 10, 3, 7, 9, 8, 17, 11, 13, 15]

TABLE1 = [
    ((0, 1), False, [("019ci", 9), ("37ce", 2), ("269h", 4)], 15, 17),
    ((0, 3), False, [("0357bf", 4), ("246h", 1), ("7acei", 1)], 6, 7),
    ((0, 4), False, [("0468f", 8), ("7acfg", 1), ("25adh", 1)], 10, 11),
    ((0, 10), False, [("057abf", 7), ("269h", 1), ("07acf", 1)], 9, 10),
    ((0, 14), False, [("0269e", 8), ("37ch", 1), ("24dh", 1)], 10, 11),
    ((0, 16), False, [("0269g", 7), ("24dh", 1), ("07cfg", 1)], 9, 10),
    ((0, 17), False, [("0269h", 7), ("07ci", 1), ("48deg", 6)], 14, 15),
    ((1, 2), False, [("129cg", 6), ("129ch", 1), ("07cf", 1)], 8, 9),
    ((1, 5), False, [("135dh", 8), ("246h", 1), ("7acei", 1)], 10, 11),
    ((1, 6), False, [("136bh", 8), ("07cf", 1), ("25adh", 1)], 10, 11),
    ((2, 3), False, [("234de", 6), ("2346h", 1), ("07cf", 1)], 8, 9),
    ((2, 7), False, [("257abeg", 6), ("27aceg", 1), ("257abh", 1)], 8, 9),
    ((2, 8), False, [("2468eg", 7), ("7acei", 1), ("268abh", 1)], 9, 10),
    ((3, 8), False, [("3468f", 8), ("246h", 1), ("7acei", 1)], 10, 11),
    ((3, 9), False, [("139ch", 4), ("26abh", 1), ("7acei", 1)], 6, 7),
    ((3, 10), False, [("13ach", 7), ("269h", 1), ("37acf", 1)], 9, 10),
    ((3, 16), False, [("346fg", 8), ("25adh", 1), ("7acei", 1)], 10, 11),
    ((3, 18), False, [("346ei", 7), ("26abh", 1), ("37cei", 1)], 9, 10),
    ((5, 6), False, [("0569f", 8), ("24dh", 1), ("07ci", 1)], 10, 11),
    ((5, 12), False, [("059cf", 7), ("26abh", 1), ("57acfg", 1)], 9, 10),
    ((11, 12), False, [("13bch", 7), ("246h", 1), ("7abcfg", 1)], 9, 10),
    ((11, 13), False, [("18abdh", 7), ("7acfg", 1), ("25abdh", 1)], 9, 10),
    ((6, 7), True, [("3467f", 7), ("13bh", 6), ("25adh", 1)], 14, 15),
    ((7, 13), True, [("347df", 7), ("059f", 6), ("26abh", 1)], 14, 15),
    ((12, 13), True, [("13cdh", 7), ("269h", 1), ("259eg", 6)], 14, 15),
    ((6, 12), True, [("069cf", 7), ("13bh", 6), ("24dh", 1)], 14, 15),
    ((6, 13), True, [("246deg", 7), ("059i", 7), ("26adh", 1)], 15, 16),
]

adj_A = [0] * 19
for u, v in EDGES_A:
    adj_A[u] |= 1 << v
    adj_A[v] |= 1 << u


def check_pillar_1_structure() -> dict:
    assert len(EDGES_A) == 51
    assert len({tuple(sorted(e)) for e in EDGES_A}) == 51
    # Involution sigma
    for v in range(19):
        assert SIGMA[SIGMA[v]] == v
        assert W[SIGMA[v]] == W[v]
    for u, v in EDGES_A:
        assert (adj_A[SIGMA[u]] >> SIGMA[v]) & 1
    assert tuple(SIGMA[v] for v in P) == Q
    # Degrees, triangles, K4-free
    degs = [adj_A[v].bit_count() for v in range(19)]
    assert min(degs) == 4 and max(degs) == 8
    seam_degs = sorted(degs[P[i]] + degs[Q_ALIGNED[i]] - 3 for i in range(4))
    assert seam_degs == [7, 7, 8, 8]
    tris = 0
    k4s = 0
    for a in range(19):
        for b in range(a + 1, 19):
            if not ((adj_A[a] >> b) & 1):
                continue
            cab = adj_A[a] & adj_A[b]
            for c in range(b + 1, 19):
                if (cab >> c) & 1:
                    tris += 1
                    cabc = cab & adj_A[c]
                    for d in range(c + 1, 19):
                        if (cabc >> d) & 1:
                            k4s += 1
    assert tris == 34 and k4s == 0
    # Independent set S = {5,8,10,11,14,16} avoiding P u Q
    S_ind = [5, 8, 10, 11, 14, 16]
    assert all(v not in P and v not in Q for v in S_ind)
    assert all(not ((adj_A[u] >> v) & 1) for u in S_ind for v in S_ind if u < v)
    return {
        "pass": True,
        "vertices": 19,
        "edges": 51,
        "triangles": 34,
        "k4_count": 0,
        "min_deg": 4,
        "max_deg": 8,
        "seam_degs": seam_degs,
        "weight_sum": sum(W),
    }


def check_pillar_2_lemma2_part1() -> dict:
    # 1. Verify all 6 clique-cover rows of Section 3
    # (S_ports, plus_vs, minus_vs, cliques, budget)
    rows = [
        (set(), [], [0, 1, 4], ["56c", "39a", "9bd", "278", "3gi", "efh"], 6),
        (set(), [4], [0, 1], ["67d", "238", "3gi", "efh"], 4),
        (set(), [1], [0], ["389", "39a", "bcd", "ghi"], 4),
        (set(), [0], [], ["56c", "9bd", "789", "2fi"], 4),
        ({"P"}, [], [0], ["3a", "3gi", "efh"], 3),
        ({"P"}, [0], [], ["fi"], 1),
    ]
    for sports, plus_vs, minus_vs, cliques, budget in rows:
        adj_c = list(adj_A)
        # Add h_P if P not in sports, add h_Q if Q not in sports
        if "P" not in sports:
            adj_c[7] |= 1 << 12; adj_c[12] |= 1 << 7
        if "Q" not in sports:
            adj_c[2] |= 1 << 17; adj_c[17] |= 1 << 2
        forced_in = list(plus_vs) + ([7, 12] if "P" in sports else [])
        removed = set(minus_vs)
        for v in forced_in:
            removed.add(v)
            for u in range(19):
                if (adj_c[v] >> u) & 1:
                    removed.add(u)
        cost_so_far = sum(W[v] for v in plus_vs) + (3 if "P" in sports else 0)
        assert cost_so_far + budget == 6
        assert len(cliques) == budget
        cov = [0] * 19
        for clq in cliques:
            vs = [HEX[ch] for ch in clq]
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    assert (adj_c[vs[i]] >> vs[j]) & 1, f"Not clique {clq}"
            for v in vs:
                cov[v] += 1
        for v in range(19):
            if v not in removed:
                assert cov[v] >= W[v], f"Uncovered v={v} in row {cliques}"
    # 2. Exhaustive verification over ALL independent sets of A - e_P - e_Q
    adj_open = list(adj_A)
    for u, v in [(6, 13), (15, 18)]:
        adj_open[u] &= ~(1 << v)
        adj_open[v] &= ~(1 << u)
    indep_open = []
    def dfs(v: int, cur: int, forb: int) -> None:
        if v == 19:
            indep_open.append(cur)
            return
        dfs(v + 1, cur, forb)
        if not ((forb >> v) & 1):
            dfs(v + 1, cur | (1 << v), forb | adj_open[v])
    dfs(0, 0, 0)
    assert len(indep_open) == 1060
    tight = 0
    for m in indep_open:
        wI = sum(W[v] for v in range(19) if (m >> v) & 1)
        dP = (1 if ((m >> 6) & 1 and (m >> 13) & 1) else 0) - (1 if ((m >> 7) & 1 and (m >> 12) & 1) else 0)
        dQ = (1 if ((m >> 15) & 1 and (m >> 18) & 1) else 0) - (1 if ((m >> 2) & 1 and (m >> 17) & 1) else 0)
        assert wI <= 6 + dP + dQ
        if wI == 6 + dP + dQ:
            tight += 1
    return {
        "pass": True,
        "clique_cover_rows_verified": 6,
        "indep_sets_A_open": len(indep_open),
        "tight_indep_sets": tight,
    }


def check_pillar_3_colorings_and_unimodular_17x17() -> dict:
    adj_hpq = list(adj_A)
    for u, v in [(7, 12), (2, 17)]:
        adj_hpq[u] |= 1 << v
        adj_hpq[v] |= 1 << u
    for s in COLS:
        assert len(s) == 19
        for u in range(19):
            for v in range(u + 1, 19):
                if (adj_hpq[u] >> v) & 1:
                    assert s[u] != s[v]
        for c in "0123":
            vs = [v for v in range(19) if s[v] == c]
            assert sum(W[v] for v in vs) == 6
            assert sum(1 for v in vs if v in P) == 1
            assert sum(1 for v in vs if v in Q) == 1
    # 17x17 minor & exact integer inverse
    rows_17 = [[1 if COLS[0][v] == c else 0 for v in range(19)] for c in "0123"]
    for ci in range(1, 5):
        for c in "012":
            rows_17.append([1 if COLS[ci][v] == c else 0 for v in range(19)])
    rows_17.append([1 if COLS[5][v] == "0" else 0 for v in range(19)])
    # Nullspace vectors 6*1_P - w and 6*1_Q - w annihilate all 17 rows
    nP = [6 * (1 if v in P else 0) - W[v] for v in range(19)]
    nQ = [6 * (1 if v in Q else 0) - W[v] for v in range(19)]
    for row in rows_17:
        assert sum(row[v] * nP[v] for v in range(19)) == 0
        assert sum(row[v] * nQ[v] for v in range(19)) == 0
    M = [[Fraction(rows_17[i][c]) for c in COL_ORDER_17] for i in range(17)]
    aug = [M[i] + [Fraction(1 if i == j else 0) for j in range(17)] for i in range(17)]
    for i in range(17):
        piv = next(r for r in range(i, 17) if aug[r][i] != 0)
        aug[i], aug[piv] = aug[piv], aug[i]
        d = aug[i][i]
        aug[i] = [x / d for x in aug[i]]
        for r in range(17):
            if r != i and aug[r][i] != 0:
                fac = aug[r][i]
                aug[r] = [aug[r][c] - fac * aug[i][c] for c in range(34)]
    Minv = [[int(aug[i][17 + j]) for j in range(17)] for i in range(17)]
    assert all(aug[i][17 + j].denominator == 1 for i in range(17) for j in range(17))
    for i in range(17):
        for j in range(17):
            assert sum(int(M[i][k]) * Minv[k][j] for k in range(17)) == (1 if i == j else 0)
    return {
        "pass": True,
        "four_colorings_verified": 6,
        "det_17x17_abs": 1,
        "inverse_max_abs_entry": max(abs(x) for row in Minv for x in row),
        "M_inv_int": Minv,
    }


def check_pillar_4_table1_27_orbits() -> dict:
    covered = set()
    for (u, v), add_hP, sets, m_exp, q_exp in TABLE1:
        adj_K = list(adj_A)
        if add_hP:
            adj_K[7] |= 1 << 12
            adj_K[12] |= 1 << 7
        adj_K[u] &= ~(1 << v)
        adj_K[v] &= ~(1 << u)
        m_tot = w_tot = p_tot = q_tot = 0
        for word, mult in sets:
            vs = [HEX[ch] for ch in word]
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    assert not ((adj_K[vs[i]] >> vs[j]) & 1)
            m_tot += mult
            w_tot += mult * sum(W[x] for x in vs)
            p_tot += mult * sum(1 for x in vs if x in P)
            q_tot += mult * sum(1 for x in vs if x in Q)
        assert m_tot == m_exp and w_tot == 6 * q_exp and p_tot == q_exp and q_tot == q_exp and q_exp > m_exp
        covered.add(tuple(sorted((u, v))))
        covered.add(tuple(sorted((SIGMA[u], SIGMA[v]))))
    assert len(covered) == 51
    return {
        "pass": True,
        "orbit_rows_verified": 27,
        "total_edges_covered": 51,
    }


def _build_block(keep_eP: bool, keep_eQ: bool):
    adj = list(adj_A)
    if not keep_eP:
        adj[6] &= ~(1 << 13); adj[13] &= ~(1 << 6)
    if not keep_eQ:
        adj[15] &= ~(1 << 18); adj[18] &= ~(1 << 15)
    ia = [0] * 11
    for i, u in enumerate(INT_VERTS):
        for j, v in enumerate(INT_VERTS):
            if (adj[u] >> v) & 1:
                ia[i] |= 1 << j
    ai = [0] * (1 << 11)
    for m in range(1, 1 << 11):
        lsb = m & -m
        i = lsb.bit_length() - 1
        a1 = ai[m ^ lsb]
        a2 = 1 + ai[m & ~(ia[i] | lsb)]
        ai[m] = a1 if a1 >= a2 else a2
    comp = [[False] * 7 for _ in range(7)]
    forb = [[0] * 7 for _ in range(7)]
    for bpi, mP in enumerate(INDEP_C4):
        pv = [P[j] for j in range(4) if (mP >> j) & 1]
        if any((adj[x] >> y) & 1 for x in pv for y in pv if x < y):
            continue
        for bqi, mQ in enumerate(INDEP_C4):
            qv = [Q_ALIGNED[j] for j in range(4) if (mQ >> j) & 1]
            if any((adj[x] >> y) & 1 for x in qv for y in qv if x < y):
                continue
            if any((adj[x] >> y) & 1 for x in pv for y in qv):
                continue
            comp[bpi][bqi] = True
            fm = 0
            for ii, u in enumerate(INT_VERTS):
                if any((adj[u] >> x) & 1 for x in pv + qv):
                    fm |= 1 << ii
            forb[bpi][bqi] = fm
    return ai, comp, forb


def check_pillars_5_and_6_exact_hall_ratios() -> tuple[dict, dict]:
    # 1. Exact bitmask DP on G_1 = A (all 2^19 - 1 nonempty subgraphs)
    alpha_G1 = bytearray(1 << 19)
    for m in range(1, 1 << 19):
        lsb = m & -m
        v = lsb.bit_length() - 1
        a1 = alpha_G1[m ^ lsb]
        a2 = 1 + alpha_G1[m & ~(adj_A[v] | lsb)]
        alpha_G1[m] = a1 if a1 >= a2 else a2
    max_r1 = max(Fraction(m.bit_count(), alpha_G1[m]) for m in range(1, 1 << 19))
    assert max_r1 == Fraction(15, 4)
    maximizers_G1 = [m for m in range(1, 1 << 19) if Fraction(m.bit_count(), alpha_G1[m]) == max_r1]
    assert len(maximizers_G1) == 9
    max_2v7a_G1 = max(2 * m.bit_count() - 7 * alpha_G1[m] for m in range(1, 1 << 19))
    assert max_2v7a_G1 == 2

    # Verify explicit 11-vertex witness H_11 strictly avoiding Q (hence in EVERY G_t, t >= 1!)
    H11 = [0, 1, 3, 4, 5, 6, 7, 9, 10, 12, 13]
    assert len(H11) == 11 and all(v not in Q for v in H11)
    m11 = sum(1 << v for v in H11)
    assert alpha_G1[m11] == 3
    # Verify explicit 15-vertex witness H_15 for G_1
    H15 = [0, 1, 2, 3, 4, 5, 6, 7, 9, 12, 13, 14, 15, 17, 18]
    assert len(H15) == 15
    assert alpha_G1[sum(1 << v for v in H15)] == 4

    # 2. Exact 162-state max-plus seam-DP automaton for ALL t >= 2!
    aL, cL, fL = _build_block(True, False)
    aM, cM, fM = _build_block(False, False)
    aR, cR, fR = _build_block(False, True)

    init_states = {}
    for uP in range(16):
        szP = uP.bit_count()
        vbp = [i for i, m in enumerate(INDEP_C4) if (m & uP) == m]
        for uQ in range(16):
            szQ = uQ.bit_count()
            vbq = [i for i, m in enumerate(INDEP_C4) if (m & uQ) == m]
            for uInt in range(1 << 11):
                sz = szP + szQ + uInt.bit_count()
                if sz == 0:
                    continue
                fout = [-1] * 7
                M = -1
                for bqi in vbq:
                    bv = -1
                    bqsz = INDEP_C4[bqi].bit_count()
                    for bpi in vbp:
                        if not cL[bpi][bqi]:
                            continue
                        val = INDEP_C4[bpi].bit_count() + bqsz + aL[uInt & ~fL[bpi][bqi]]
                        if val > bv:
                            bv = val
                    fout[bqi] = bv
                    if bv > M:
                        M = bv
                st = (uQ, tuple(M - fout[b] if fout[b] >= 0 else -1 for b in range(7)))
                if sz > init_states.get((st, M), -1):
                    init_states[(st, M)] = sz

    def compress(ai, comp, forb):
        tr = {}
        for uP in range(16):
            vbp = [i for i, m in enumerate(INDEP_C4) if (m & uP) == m]
            for uQ in range(16):
                szQ = uQ.bit_count()
                vbq = [i for i, m in enumerate(INDEP_C4) if (m & uQ) == m]
                mm = {}
                for uInt in range(1 << 11):
                    dV = szQ + uInt.bit_count()
                    kt = tuple(
                        INDEP_C4[bqi].bit_count() + ai[uInt & ~forb[bpi][bqi]] if comp[bpi][bqi] else -1
                        for bpi in vbp
                        for bqi in vbq
                    )
                    if dV > mm.get(kt, (-1, 0))[0]:
                        mm[kt] = (dV, uInt)
                tr[(uP, uQ)] = (vbp, vbq, list(mm.items()))
        return tr

    trM = compress(aM, cM, fM)
    trR = compress(aR, cR, fR)

    start_set = sorted({st for (st, _) in init_states})
    visited = set(start_set)
    q = deque(start_set)
    edges = {}
    while q:
        st = q.popleft()
        uP, d_in = st
        ed = {}
        for uQ in range(16):
            vbp, vbq, mats = trM[(uP, uQ)]
            nbq = len(vbq)
            for kt, (dV, uInt) in mats:
                fout = [-1000] * 7
                M = -1000
                for ibp, bpi in enumerate(vbp):
                    base = -d_in[bpi]
                    ro = ibp * nbq
                    for ibq, bqi in enumerate(vbq):
                        val = kt[ro + ibq]
                        if val >= 0 and base + val > fout[bqi]:
                            fout[bqi] = base + val
                            if base + val > M:
                                M = base + val
                st2 = (uQ, tuple(M - fout[b] if fout[b] > -500 else -1 for b in range(7)))
                if st2 not in visited:
                    visited.add(st2)
                    q.append(st2)
                dm = ed.setdefault(st2, {})
                if dV > dm.get(M, (-1, 0))[0]:
                    dm[M] = (dV, uInt)
        edges[st] = ed

    states = sorted(visited)
    assert len(states) == 162
    sidx = {s: i for i, s in enumerate(states)}
    N = len(states)
    flat = [
        (sidx[s1], sidx[s2], dV, dA, uInt)
        for s1, ed in edges.items()
        for s2, dm in ed.items()
        for dA, (dV, uInt) in dm.items()
    ]
    end_pairs = [None] * N
    for s1 in states:
        u = sidx[s1]
        uP, d_in = s1
        bd = {}
        for uQ in range(16):
            vbp, vbq, mats = trR[(uP, uQ)]
            nbq = len(vbq)
            for kt, (dV, _) in mats:
                M = -1000
                for ibp, bpi in enumerate(vbp):
                    base = -d_in[bpi]
                    ro = ibp * nbq
                    for ibq in range(nbq):
                        val = kt[ro + ibq]
                        if val >= 0 and base + val > M:
                            M = base + val
                if dV > bd.get(M, -1):
                    bd[M] = dV
        end_pairs[u] = list(bd.items())

    def solve_potential(p: int, q_w: int) -> tuple[list[int], int]:
        NEG = -10**18
        pot = [NEG] * N
        for (st, alpha), V in init_states.items():
            u = sidx[st]
            val = q_w * V - p * alpha
            if val > pot[u]:
                pot[u] = val
        for it in range(N + 1):
            ch = False
            for u, v, dV, dA, _ in flat:
                if pot[u] == NEG:
                    continue
                cand = pot[u] + q_w * dV - p * dA
                if cand > pot[v]:
                    pot[v] = cand
                    ch = True
                    assert it < N, f"Positive cycle at {p}/{q_w}"
            if not ch:
                break
        # Independently verify all 3 inductive Bellman inequalities!
        for (st, alpha), V in init_states.items():
            assert q_w * V - p * alpha <= pot[sidx[st]]
        for u, v, dV, dA, _ in flat:
            assert pot[u] + q_w * dV - p * dA <= pot[v]
        max_end = max(pot[u] + q_w * dV - p * dA for u in range(N) for dA, dV in end_pairs[u])
        return pot, max_end

    pot_11_3, bound_11_3 = solve_potential(11, 3)
    assert bound_11_3 == 0  # EXACT: 3*|V(H)| <= 11*alpha(H) for ALL t >= 2!

    pot_7_2, bound_7_2 = solve_potential(7, 2)
    assert bound_7_2 == 2  # EXACT: 2*|V(H)| <= 7*alpha(H) + 2 for ALL t >= 2!

    # Find an EXPLICIT zero-weight periodic cycle in the middle block at (p=7, q=2)!
    # Tight edges: pot_7_2[u] + 2*dV - 7*dA == pot_7_2[v] with dA > 0!
    tight_adj = [[] for _ in range(N)]
    for u, v, dV, dA, uInt in flat:
        if dA > 0 and pot_7_2[u] + 2 * dV - 7 * dA == pot_7_2[v]:
            tight_adj[u].append((v, dV, dA, uInt))
    # Find shortest cycle in tight_adj via BFS from each vertex
    best_cyc = None
    for src in range(N):
        parent = {}
        dq = deque([src])
        found = None
        while dq and found is None:
            cur = dq.popleft()
            for nxt, dV, dA, uInt in tight_adj[cur]:
                if nxt == src:
                    found = (cur, dV, dA, uInt)
                    break
                if nxt not in parent:
                    parent[nxt] = (cur, dV, dA, uInt)
                    dq.append(nxt)
        if found is not None:
            # Reconstruct cycle
            cyc = [(found[0], src, found[1], found[2], found[3])]
            cur = found[0]
            while cur != src:
                prv, dV, dA, uInt = parent[cur]
                cyc.append((prv, cur, dV, dA, uInt))
                cur = prv
            cyc.reverse()
            if best_cyc is None or len(cyc) < len(best_cyc):
                best_cyc = cyc
    assert best_cyc is not None
    cyc_V = sum(x[2] for x in best_cyc)
    cyc_A = sum(x[3] for x in best_cyc)
    assert Fraction(cyc_V, cyc_A) == Fraction(7, 2)

    p5 = {
        "pass": True,
        "rho_G1_exact": "15/4",
        "rho_G1_maximizers": len(maximizers_G1),
        "witness_H15_G1": H15,
        "rho_Gt_exact_all_t_ge_2": "11/3",
        "uniform_gap_all_t_ge_2": "1/3",
        "witness_H11_avoiding_Q": H11,
        "automaton_states": N,
        "automaton_flat_edges": len(flat),
        "pot_11_3_min_max": [min(pot_11_3), max(pot_11_3)],
        "max_3V_minus_11alpha_all_t_ge_2": bound_11_3,
    }
    p6 = {
        "pass": True,
        "max_2V_minus_7alpha_G1": max_2v7a_G1,
        "max_2V_minus_7alpha_all_t_ge_2": bound_7_2,
        "pot_7_2_min_max": [min(pot_7_2), max(pot_7_2)],
        "exact_max_cycle_mean": "7/2",
        "periodic_cycle_period_blocks": len(best_cyc),
        "periodic_cycle_delta_V": cyc_V,
        "periodic_cycle_delta_alpha": cyc_A,
    }
    return p5, p6


def main() -> None:
    p1 = check_pillar_1_structure()
    p2 = check_pillar_2_lemma2_part1()
    p3 = check_pillar_3_colorings_and_unimodular_17x17()
    p4 = check_pillar_4_table1_27_orbits()
    p5, p6 = check_pillars_5_and_6_exact_hall_ratios()

    # Save compact report (omit full 17x17 inverse from summary? Keep it! It's tiny ~1KB!)
    report = {
        "paper": "arXiv:2612.00735",
        "author": "Zhou Guofei",
        "pillar_1_block_structure": p1,
        "pillar_2_lemma2_part1_exhaustive": p2,
        "pillar_3_colorings_and_17x17_unimodular": p3,
        "pillar_4_table1_27_orbits": p4,
        "pillar_5_exact_hall_ratio_15_4_and_11_3": p5,
        "pillar_6_sharp_affine_7_2_law_and_cycle": p6,
    }
    assert all(report[k]["pass"] for k in report if k.startswith("pillar_"))
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    report["sha256"] = digest

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "fractionally_4_critical_triangulations_sharp_cert.json"
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    print("PILLAR 1 (19v/51e/34tri/K4-free/sigma/seam-degs): PASS")
    print("PILLAR 2 (6 Clique Covers + All 1060 Indep Sets): PASS")
    print("PILLAR 3 (6 4-Colorings + Exact 17x17 Int Inverse): PASS")
    print("PILLAR 4 (All 27 Table 1 Orbits = 51/51 Edges): PASS")
    print(f"PILLAR 5 (EXACT rho(G_1)=15/4, rho(G_t)=11/3 ALL t>=2, 162-state pot): PASS")
    print(f"PILLAR 6 (2|H|<=7a+2 ALL t>=1, EXACT 7/2 periodic cycle period={p6['periodic_cycle_period_blocks']}, dV={p6['periodic_cycle_delta_V']}, dA={p6['periodic_cycle_delta_alpha']}): PASS")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
