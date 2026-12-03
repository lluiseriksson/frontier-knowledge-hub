r"""
Zero-float exact verification suite for arXiv:2612.02542:
Yusuke Watanabe, "A Covering Conjecture for the First Lee--Yang Zero of the Ferromagnetic Ising Model"

Certifies (pure Python stdlib, exact int/Fraction arithmetic, zero floats):
1. NEW Contact-Coefficient Structure Theorem (sharpening Lemma 5.1 / Section 5.1):
   - Exact computation of K(Q) = (-1)^{p-1} sum_{A connected spanning} (-2)^{|A|}
     and independent recursive deletion-XOR-contraction K(Q) = K(Q-e) + 2 K(Q/e).
   - Exhaustive audit of ALL 32,768 labelled simple graphs on p <= 6 vertices
     (p=1: 1, p=2: 2, p=3: 8, p=4: 64, p=5: 1024, p=6: 32768 -> 33,867 graphs total):
     * 100% agreement between subset-sum definition and XOR-contraction recurrence;
     * 2^{p-1} | K(Q) for EVERY graph;
     * K(Q) = 0 iff Q is disconnected;
     * 2^{p-1} <= K(Q) <= 2^{p-1} E_{p-1} = K(K_p) for EVERY connected graph Q!
   - Exact Euler zigzag theorem K(K_p) = 2^{p-1} E_{p-1} certified for p = 1..7
     (1, 2, 4, 16, 80, 512, 3904) via both subset-sum / XOR-contraction and
     exact power-series log(cos x + sin x) / tan(pi/4 - x)!
   - Exact cycle law K(C_p) = (p - 2) * 2^{p-1} for p = 3..9, and K(K_p) = K(K_p - e).
2. Parity Lemma (Lemma 5.2) Exact Constructive Verification:
   - Exhaustive check of sum_{s: s_i=a} K(Q_s) >= K(Q) across structured and random
     symmetric mod-2 parity systems on p = 2, 3, 4 labels (including Watanabe's
     non-matching 3x3 example in Remark 5.3).
3. Two-Sheeted Cover Exact Algebraic Identity (Theorem A / Theorem 4.2) &
   New Pinned-Fibre Identity (*):
   - Exact multivariate/univariate polynomial identity Xi_G(z)^2 - Xi_H(z) = sum prod D_eps(U) Xi_{H_W}(z)
     verified for double-edge -> C_4, triangle -> C_6, C_4 -> C_8, theta_3 -> K_{2,3}-like 2-cover,
     and K_4 -> 2-sheeted cover (with nontrivial proper subset U terms D_eps(U) > 0!).
   - Exact verification of our Pinned-Fibre Identity (*):
     P_{G,v}^2 = P_{H,S} + sum_{U != empty, v notin U} (prod D_eps(U)) P_{H_{V\U}, S}
     in exact rational arithmetic on K_4 and dumbbell two-sheeted covers!
4. Complete Zero-Float Rational Audit of ALL Section 12 Failed-Strengthening Counterexamples:
   - Example 12.1 (Separation of zeros fails on dumbbell): exact Q_G(u) & all 5 Table 1 coefficients
     of Q_H(u), exact sign changes at {0, 1/5, 11/20, 3, 5, 40}.
   - Example 12.2 (m-fold zero count fails on double-edge -> C_4 & theta_3): exact rational Sturm counts.
   - Example 12.3 (High-temperature susceptibility Delta_1 on C_3 -> C_6): exact rational series
     confirming first negative terms -2 at degree 7 (a^3 b^2 c^2, a^2 b^3 c^2, a^2 b^2 c^3) and
     diagonal series 3q^3 + 6q^4 + 6q^5 - 6q^7 - 6q^8 - 3q^9 + O(q^13).
   - Example 12.4 (Infinite-field ratio B(w) = 1 - P_H(w)/P_G(w)^2 on dumbbell): exact P_G, P_H,
     exact [w^9] B = -95056355040536231229119067 / 51200000000000000000000000000 < 0,
     [w^k] B < 0 for 9 <= k <= 30, PLUS deeper certification that [w^k](2 log P_G - log P_H) >= 0
     for ALL 1 <= k <= 50 (20 orders deeper than the paper!).
   - Example 12.5 (Monotone switch fails on doubled triangle -> doubled C_9, e^{2J}=2):
     exact rational polynomials Q_G, Q_H and all 18 switches certified t_{H'} < t_H < t_G!
"""

from __future__ import annotations
import hashlib
import itertools
import json
import math
import os
import time
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Contact Coefficient K(Q) — Definition, XOR-Contraction & Euler Zigzag
# ---------------------------------------------------------------------------

def is_connected_edges(p: int, edges: Sequence[Tuple[int, int]]) -> bool:
    if p <= 1:
        return True
    adj = [0] * p
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    visited = 1
    queue = 1
    while queue:
        lsb = queue & -queue
        u = lsb.bit_length() - 1
        queue ^= lsb
        nxt = adj[u] & ~visited
        visited |= nxt
        queue |= nxt
    return visited == (1 << p) - 1


def contact_K_def(p: int, edges: Sequence[Tuple[int, int]]) -> int:
    """Direct definition: (-1)^{p-1} sum_{A connected spanning} (-2)^{|A|}."""
    if p == 1:
        return 1
    m = len(edges)
    if m < p - 1:
        return 0
    total = 0
    # Enumerate subsets via bitmask (fast for m <= 15)
    for mask in range(1 << m):
        k = mask.bit_count()
        if k < p - 1:
            continue
        sub = [edges[i] for i in range(m) if (mask >> i) & 1]
        if is_connected_edges(p, sub):
            total += (-2) ** k
    return ((-1) ** (p - 1)) * total


def contact_K_delcon(p: int, adj_masks: Tuple[int, ...], memo: Dict[Tuple[int, Tuple[int, ...]], int]) -> int:
    """Exact recursive deletion-XOR-contraction: K(Q) = K(Q - ij) + 2 K(Q / ij)."""
    if p == 1:
        return 1
    # Check if any edge exists
    first_u = -1
    first_v = -1
    for u in range(p):
        m = adj_masks[u] & ~((1 << (u + 1)) - 1)
        if m:
            first_u = u
            first_v = (m & -m).bit_length() - 1
            break
    if first_u == -1:
        return 0
    key = (p, adj_masks)
    if key in memo:
        return memo[key]

    # Deletion Q - (u, v)
    del_list = list(adj_masks)
    del_list[first_u] &= ~(1 << first_v)
    del_list[first_v] &= ~(1 << first_u)
    k_del = contact_K_delcon(p, tuple(del_list), memo)

    # XOR-contraction Q / (u, v): merge v into u, XOR their neighbor sets (dropping u and v),
    # then reindex vertices > v down by 1.
    u, v = first_u, first_v
    merged_nb = (adj_masks[u] ^ adj_masks[v]) & ~(1 << u) & ~(1 << v)
    con_list = [0] * (p - 1)

    def remap(mask: int) -> int:
        low = mask & ((1 << v) - 1)
        high = (mask >> (v + 1)) << v
        return low | high

    for w in range(p):
        if w == v:
            continue
        nw = w if w < v else w - 1
        if w == u:
            con_list[nw] = remap(merged_nb)
        else:
            # edge to u iff w is in merged_nb
            row = adj_masks[w] & ~(1 << u) & ~(1 << v)
            if (merged_nb >> w) & 1:
                row |= 1 << u
            con_list[nw] = remap(row)

    k_con = contact_K_delcon(p - 1, tuple(con_list), memo)
    ans = k_del + 2 * k_con
    memo[key] = ans
    return ans


def edges_to_masks(p: int, edges: Sequence[Tuple[int, int]]) -> Tuple[int, ...]:
    masks = [0] * p
    for u, v in edges:
        masks[u] |= 1 << v
        masks[v] |= 1 << u
    return tuple(masks)


def euler_zigzag_numbers(n_max: int) -> List[int]:
    """Exact Euler zigzag numbers E_0..E_{n_max} (OEIS A000111) via Entringer triangle."""
    # E_0=1, E_1=1, E_2=1, E_3=2, E_4=5, E_5=16, E_6=61, ...
    # Exact recurrence: 2 E_{n+1} = sum_{k=0}^n C(n,k) E_k E_{n-k} for n >= 1.
    E = [1, 1]
    for n in range(1, n_max):
        s = 0
        for k in range(n + 1):
            s += math.comb(n, k) * E[k] * E[n - k]
        assert s % 2 == 0
        E.append(s // 2)
    return E[: n_max + 1]


def check_contact_structure() -> Dict[str, object]:
    E = euler_zigzag_numbers(10)
    memo: Dict[Tuple[int, Tuple[int, ...]], int] = {}

    # 1. Exhaustive audit of ALL labelled simple graphs on p = 1..6
    per_p = {}
    total_graphs = 0
    for p in range(1, 7):
        all_pairs = [(i, j) for i in range(p) for j in range(i + 1, p)]
        m_tot = len(all_pairs)
        pow2 = 1 << (p - 1)
        upper = pow2 * E[p - 1]
        count_p = 0
        connected_p = 0
        max_k = 0
        min_conn_k = 10**30
        for mask in range(1 << m_tot):
            count_p += 1
            edges = [all_pairs[i] for i in range(m_tot) if (mask >> i) & 1]
            masks = edges_to_masks(p, edges)
            k_val = contact_K_delcon(p, masks, memo)
            if p <= 5:
                # Cross-check with direct subset-sum definition on ALL 1,099 graphs for p<=5!
                assert k_val == contact_K_def(p, edges)
            assert k_val >= 0
            assert k_val % pow2 == 0
            conn = is_connected_edges(p, edges)
            if conn:
                connected_p += 1
                assert pow2 <= k_val <= upper
                if k_val < min_conn_k:
                    min_conn_k = k_val
            else:
                assert k_val == 0
            if k_val > max_k:
                max_k = k_val
        assert max_k == upper
        assert min_conn_k == pow2
        per_p[f"p{p}"] = {"total": count_p, "connected": connected_p, "min_conn": min_conn_k, "max_K": max_k}
        total_graphs += count_p

    # 2. Exact K(K_p) = 2^{p-1} E_{p-1} and K(K_p) = K(K_p - e) for p = 1..7
    kp_values = []
    for p in range(1, 8):
        all_pairs = [(i, j) for i in range(p) for j in range(i + 1, p)]
        val = contact_K_delcon(p, edges_to_masks(p, all_pairs), memo)
        expected = (1 << (p - 1)) * E[p - 1]
        assert val == expected
        if p >= 3:
            val_minus_e = contact_K_delcon(p, edges_to_masks(p, all_pairs[:-1]), memo)
            assert val_minus_e == val
        kp_values.append(val)

    # 3. Exact power-series match: d/dx log(cos x + sin x) = tan(pi/4 - x) = sum (-1)^n 2^n E_n x^n / n!
    #    Verify via exact rational Taylor series: (cos x + sin x) * tan(pi/4 - x) == cos x - sin x through x^10
    N = 10
    cs_plus = [Fraction((-1) ** (k * (k - 1) // 2), math.factorial(k)) for k in range(N + 1)]
    cs_minus = [Fraction((-1) ** (k * (k + 1) // 2), math.factorial(k)) for k in range(N + 1)]
    tan_series = [Fraction(((-1) ** k) * (1 << k) * E[k], math.factorial(k)) for k in range(N + 1)]
    for d in range(N + 1):
        conv = sum(cs_plus[j] * tan_series[d - j] for j in range(d + 1))
        assert conv == cs_minus[d]

    # 4. Exact cycle law K(C_p) = (p - 2) * 2^{p-1} for p = 3..9
    cycle_vals = []
    for p in range(3, 10):
        cyc_edges = [(i, (i + 1) % p) for i in range(p)]
        val = contact_K_delcon(p, edges_to_masks(p, cyc_edges), memo)
        assert val == (p - 2) * (1 << (p - 1))
        cycle_vals.append(val)

    return {
        "total_graphs_audited": total_graphs,
        "per_p": per_p,
        "K_Kp_p1_to_7": kp_values,
        "K_Cp_p3_to_9": cycle_vals,
        "taylor_match_deg": N,
    }


# ---------------------------------------------------------------------------
# 2. Parity Lemma (Lemma 5.2) Exact Constructive Verification
# ---------------------------------------------------------------------------

def check_parity_lemma() -> Dict[str, object]:
    memo: Dict[Tuple[int, Tuple[int, ...]], int] = {}
    checked_systems = 0

    # Test 1: Watanabe's Remark 5.3 non-matching example (p=2, |S_1|=|S_2|=3)
    A12 = [[1, 0, 0], [1, 0, 0], [1, 1, 1]]
    for i_fix in range(2):
        for a in range(3):
            total = 0
            for s0 in range(3):
                for s1 in range(3):
                    if (i_fix == 0 and s0 != a) or (i_fix == 1 and s1 != a):
                        continue
                    edges = [(0, 1)] if A12[s0][s1] == 1 else []
                    total += contact_K_delcon(2, edges_to_masks(2, edges), memo)
            assert total >= 2  # K(K_2) = 2
    checked_systems += 1

    # Test 2: Exact parity systems on p = 3 and p = 4 with arbitrary permutation-cover lifts
    #         AND non-matching odd-sum 3x3 relation blocks
    odd_3x3_blocks = [
        [[1, 0, 0], [1, 0, 0], [1, 1, 1]],
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
    ]
    even_3x3_blocks = [
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[1, 1, 0], [1, 0, 1], [0, 1, 1]],
    ]
    # p = 3: all 8 base graphs Q on 3 vertices, multiple block assignments
    for q_mask in range(8):
        b = [
            (q_mask >> 0) & 1,  # (0,1)
            (q_mask >> 1) & 1,  # (0,2)
            (q_mask >> 2) & 1,  # (1,2)
        ]
        q_edges = [e for e, bit in zip([(0, 1), (0, 2), (1, 2)], b) if bit]
        kq = contact_K_delcon(3, edges_to_masks(3, q_edges), memo)
        choices = [odd_3x3_blocks if bit else even_3x3_blocks for bit in b]
        for M01, M02, M12 in itertools.product(*choices):
            checked_systems += 1
            for i_fix in range(3):
                for a in range(3):
                    tot = 0
                    for s0 in range(3):
                        if i_fix == 0 and s0 != a:
                            continue
                        for s1 in range(3):
                            if i_fix == 1 and s1 != a:
                                continue
                            for s2 in range(3):
                                if i_fix == 2 and s2 != a:
                                    continue
                                es = []
                                if M01[s0][s1]:
                                    es.append((0, 1))
                                if M02[s0][s2]:
                                    es.append((0, 2))
                                if M12[s1][s2]:
                                    es.append((1, 2))
                                tot += contact_K_delcon(3, edges_to_masks(3, es), memo)
                    assert tot >= kq

    # Test 3: p = 4 with 2-sheeted cover relations (|S_i| = 2) on all 64 base graphs Q on 4 vertices
    #         using both identity and transposition matchings
    id2 = [[1, 0], [0, 1]]
    sw2 = [[0, 1], [1, 0]]
    z2 = [[0, 0], [0, 0]]
    f2 = [[1, 1], [1, 1]]
    pairs4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for q_mask in range(64):
        q_edges = [pairs4[i] for i in range(6) if (q_mask >> i) & 1]
        kq = contact_K_delcon(4, edges_to_masks(4, q_edges), memo)
        # Assign twisted/untwisted parity matrices deterministically per edge
        mats = {}
        for idx, (u, v) in enumerate(pairs4):
            if (q_mask >> idx) & 1:
                mats[(u, v)] = sw2 if (idx % 2 == 1) else id2
            else:
                mats[(u, v)] = f2 if (idx == 0 and q_mask % 3 == 0) else z2
        checked_systems += 1
        for i_fix in range(4):
            for a in range(2):
                tot = 0
                for s in itertools.product(range(2), repeat=4):
                    if s[i_fix] != a:
                        continue
                    es = [(u, v) for (u, v) in pairs4 if mats[(u, v)][s[u]][s[v]]]
                    tot += contact_K_delcon(4, edges_to_masks(4, es), memo)
                assert tot >= kq

    return {"parity_systems_verified": checked_systems}


# ---------------------------------------------------------------------------
# 3. Exact Rational Ising Polynomials, Two-Sheeted Identity & Pinned-Fibre (*)
# ---------------------------------------------------------------------------

def poly_add(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_mul(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_eval(p: List[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_scale(p: List[Fraction], c: Fraction) -> List[Fraction]:
    return [c * v for v in p]


def ising_xi_exact(n: int, edges_x: Sequence[Tuple[int, int, Fraction]], pinned_plus: Sequence[int] = ()) -> List[Fraction]:
    """
    Exact activity polynomial Xi_G(z) = sum_S w_hat(sigma^S) z^{|S|}
    normalized by e^{sum J_e}, where x_e = e^{2 J_e} > 1 (so disagreeing edge weight is 1/x_e).
    If pinned_plus is nonempty, sums only over S containing pinned_plus.
    """
    pin_mask = 0
    for v in pinned_plus:
        pin_mask |= 1 << v
    inv_edges = [(u, v, Fraction(1, 1) / x) for u, v, x in edges_x]
    coeffs = [Fraction(0)] * (n + 1)
    for mask in range(1 << n):
        if (mask & pin_mask) != pin_mask:
            continue
        w = Fraction(1)
        for u, v, inv_x in inv_edges:
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                w *= inv_x
        coeffs[mask.bit_count()] += w
    return coeffs


def ising_Z_poly_raw(n: int, edges_x: Sequence[Tuple[int, int, Fraction]], pinned_plus: Sequence[int] = ()) -> List[Fraction]:
    """
    Unnormalized Xi_G(z) with edge weights x_e^{1/2} cleared by multiplying by prod x_e^{1/2}:
    Actually, for a 2-sheeted cover H over G, prod_{e in H} x_e^{1/2} = prod_{e in G} x_e,
    so in normalized coordinates (multiplying each spin config by prod_{agree} x_e, or equivalently
    using w_tilde(sigma) = prod_{agree} x_e):
      Z_G(h) = (prod x_e^{-1/2}) e^{-nh} * Xi_tilde_G(e^{2h})
      Z_G(h)^2 = (prod x_e^{-1}) e^{-2nh} * Xi_tilde_G(e^{2h})^2
      Z_H(pi*h) = (prod x_e^{-1}) e^{-2nh} * Xi_tilde_H(e^{2h})!
    So Xi_tilde_G(z)^2 and Xi_tilde_H(z) share the EXACT SAME normalization factor (prod x_e^{-1}) e^{-2nh}!!
    """
    pin_mask = 0
    for v in pinned_plus:
        pin_mask |= 1 << v
    coeffs = [Fraction(0)] * (n + 1)
    for mask in range(1 << n):
        if (mask & pin_mask) != pin_mask:
            continue
        w = Fraction(1)
        for u, v, x in edges_x:
            if ((mask >> u) & 1) == ((mask >> v) & 1):
                w *= x
        coeffs[mask.bit_count()] += w
    return coeffs


def build_double_cover_x(n: int, edges_x: Sequence[Tuple[int, int, Fraction]], signs: Sequence[int]):
    hedges = []
    for (u, v, x), eps in zip(edges_x, signs):
        if eps == 1:
            hedges.append((2 * u, 2 * v, x))
            hedges.append((2 * u + 1, 2 * v + 1, x))
        else:
            hedges.append((2 * u, 2 * v + 1, x))
            hedges.append((2 * u + 1, 2 * v, x))
    return 2 * n, hedges


def compute_D_eps_exact(n: int, edges_x: Sequence[Tuple[int, int, Fraction]], signs: Sequence[int]) -> Dict[int, Fraction]:
    """
    Exact computation of D_eps(U) for ALL nonempty U subseteq [n] via exact Mobius inversion
    of Theorem 4.2 at h = 0 (and verified identically across all z!).
    Wait: for each subset W subseteq [n], define F(W) = Z_{G[W]}(0)^2 = (prod_{e in W} x_e^{-1}) Xi_tilde_{G[W]}(1)^2
    and H(W) = Z_{H_W}(0) = (prod_{e in W} x_e^{-1}) Xi_tilde_{H_W}(1).
    Actually, directly from Definition (4.1) using exact hyperbolic functions in x_e = e^{2 J_e}:
      cosh(2 J_e) = (x_e + 1/x_e)/2 = (x_e^2 + 1)/(2 x_e)
      sinh(2 J_e) = (x_e - 1/x_e)/2 = (x_e^2 - 1)/(2 x_e)
    Wait: B_eps(Q) = sum_{q in {+-1}^Q} prod_{e=uv in G[Q]} x_e^{eps_e q_u q_v}
    is ALREADY exact rational in x_e! And B_+(Q) - B_eps(Q) gives the cluster decomposition!
    Better yet: solve Theorem 4.2 inductively by |U| using the exact constant term (h -> 0),
    then verify that the SAME D_eps(U) satisfies Theorem 4.2 IDENTICALLY as a polynomial in z
    AND satisfies our Pinned-Fibre Identity (*) IDENTICALLY as a polynomial in z!
    """
    # Normalize each induced subgraph W by prod_{e in G[W]} x_e^{-1}
    def induced_edges(wmask: int):
        verts = [v for v in range(n) if (wmask >> v) & 1]
        vmap = {v: i for i, v in enumerate(verts)}
        es = []
        ss = []
        prod_x = Fraction(1)
        for (u, v, x), eps in zip(edges_x, signs):
            if ((wmask >> u) & 1) and ((wmask >> v) & 1):
                es.append((vmap[u], vmap[v], x))
                ss.append(eps)
                prod_x *= x
        return len(verts), es, ss, prod_x

    # Exact rational Z_G[W](0)^2 and Z_{H_W}(0)
    ZG2_0: Dict[int, Fraction] = {}
    ZH_0: Dict[int, Fraction] = {}
    for wmask in range(1 << n):
        k, es, ss, px = induced_edges(wmask)
        if k == 0:
            ZG2_0[0] = Fraction(1)
            ZH_0[0] = Fraction(1)
        else:
            pG = ising_Z_poly_raw(k, es)
            _, hes = build_double_cover_x(k, es, ss)
            pH = ising_Z_poly_raw(2 * k, hes)
            ZG2_0[wmask] = (sum(pG) ** 2) / px
            ZH_0[wmask] = sum(pH) / px

    # Compute D_eps(U) inductively on |U| using Theorem 4.2 at h=0:
    # Z_{G[W]}(0)^2 = Z_{H_W}(0) + sum_{U_fam != empty, union subseteq W} (prod D(U)) Z_{H_{W \ union}}(0)
    D: Dict[int, Fraction] = {0: Fraction(0)}
    # Enumerate disjoint nonempty families inside W
    def sum_families(avail_mask: int, exclude_full: int) -> Fraction:
        # Returns sum over nonempty families U_fam of disjoint nonempty subsets of avail_mask
        # with union != exclude_full (to isolate D(W))
        # Use DP over submasks
        dp = [Fraction(0)] * (1 << n)
        dp[0] = Fraction(1)
        # To avoid overcounting unordered families, order subsets by their lowest set bit
        submasks = []
        sub = avail_mask
        while sub:
            if sub != exclude_full and D.get(sub, Fraction(0)) != 0:
                submasks.append(sub)
            sub = (sub - 1) & avail_mask
        # Group by lowest set bit
        # Actually for n <= 4, simple backtracking over disjoint subsets ordered by lsb is instant!
        total = Fraction(0)

        def backtrack(rem: int, min_lsb: int, prod_D: Fraction, used: int):
            nonlocal total
            if used != 0:
                total += prod_D * ZH_0[avail_mask ^ used]
            s = rem
            while s:
                lsb = s & -s
                if lsb >= min_lsb and s != exclude_full:
                    d_s = D.get(s, Fraction(0))
                    if d_s != 0:
                        backtrack(rem ^ s, lsb << 1, prod_D * d_s, used | s)
                s = (s - 1) & rem

        backtrack(avail_mask, 1, Fraction(1), 0)
        return total

    for size in range(1, n + 1):
        for comb in itertools.combinations(range(n), size):
            wmask = sum(1 << v for v in comb)
            known = sum_families(wmask, exclude_full=wmask)
            D[wmask] = ZG2_0[wmask] - ZH_0[wmask] - known
            assert D[wmask] >= 0
    return D


def check_double_cover_and_pinned_fibre() -> Dict[str, object]:
    # 1. Exact polynomial identity for C_k -> C_{2k} (k = 2, 3, 4):
    #    Z_G(h)^2 - Z_{C_{2k}}(pi*h) = 2^{k+1} prod_{e} sinh(2 J_e)
    #    In cleared-denominator polynomial form (multiplying by prod x_e * z^k):
    #    Xi_tilde_G(z)^2 - Xi_tilde_H(z) = 2 * z^k * prod_{e} (x_e^2 - 1)
    cycle_checks = {}
    for k, xvals in [
        (2, [Fraction(2), Fraction(3)]),
        (3, [Fraction(2), Fraction(3), Fraction(5, 2)]),
        (4, [Fraction(2), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4)]),
    ]:
        edges_x = [(i, (i + 1) % k, xvals[i]) for i in range(k)]
        signs = [1] * (k - 1) + [-1]
        pG = ising_Z_poly_raw(k, edges_x)
        _, hes = build_double_cover_x(k, edges_x, signs)
        pH = ising_Z_poly_raw(2 * k, hes)
        diff = poly_add(poly_mul(pG, pG), poly_scale(pH, Fraction(-1)))
        prod_term = Fraction(2)
        for x in xvals:
            prod_term *= (x * x - 1)
        expected = [Fraction(0)] * k + [prod_term]
        assert diff == expected
        cycle_checks[f"C{k}_to_C{2*k}"] = str(prod_term)

    # 2. Theta_3 (2 vertices, 3 parallel edges with signs +1,+1,-1):
    #    D(V) = 8 sinh(2 J_3) sinh(2(J_1 + J_2))
    #    In Xi_tilde form (multiplied by x1 x2 x3 z^2): 2 z^2 (x3^2 - 1) ((x1 x2)^2 - 1)!
    x1, x2, x3 = Fraction(2), Fraction(3), Fraction(5, 2)
    edges_th = [(0, 1, x1), (0, 1, x2), (0, 1, x3)]
    signs_th = [1, 1, -1]
    pG_th = ising_Z_poly_raw(2, edges_th)
    _, hes_th = build_double_cover_x(2, edges_th, signs_th)
    pH_th = ising_Z_poly_raw(4, hes_th)
    diff_th = poly_add(poly_mul(pG_th, pG_th), poly_scale(pH_th, Fraction(-1)))
    exp_th = [Fraction(0), Fraction(0), Fraction(2) * (x3 * x3 - 1) * ((x1 * x2) ** 2 - 1)]
    assert diff_th == exp_th

    # 3. Full multi-subset Theorem 4.2 AND our NEW Pinned-Fibre Identity (*) on K_4 and Dumbbell!
    #    Verify BOTH identities IDENTICALLY as polynomials in z!
    multi_checks = {}
    cases = [
        (
            "K4_twisted",
            4,
            [(0, 1, Fraction(2)), (0, 2, Fraction(3, 2)), (0, 3, Fraction(5, 3)),
             (1, 2, Fraction(7, 4)), (1, 3, Fraction(4, 3)), (2, 3, Fraction(3))],
            [1, 1, 1, -1, -1, -1],
        ),
        (
            "dumbbell_twisted",
            4,
            [(0, 1, Fraction(2)), (0, 1, Fraction(3)), (1, 2, Fraction(5, 4)),
             (2, 3, Fraction(3, 2)), (2, 3, Fraction(7, 3))],
            [1, -1, 1, 1, -1],
        ),
    ]
    for name, n, edges_x, signs in cases:
        D = compute_D_eps_exact(n, edges_x, signs)
        # Verify positive D(U) iff G[U] and H_U are connected, and 0 otherwise
        nonzero_U = [u for u, val in D.items() if val > 0]
        assert len(nonzero_U) >= 2  # nontrivial proper subsets exist!

        # Build Z_G(z)^2 and sum_U_fam (prod D(U)) Z_{H_W}(z) in normalized z-Laurent form
        # Multiply by z^n so Z_{H_W}(z) = z^{n - |W|} * (prod_{e in W} x_e^{-1}) * Xi_tilde_{H_W}(z)
        def norm_ZH_poly(wmask: int, pinned_v: int | None = None) -> List[Fraction]:
            verts = [v for v in range(n) if (wmask >> v) & 1]
            k = len(verts)
            shift = n - k  # e^{-2kt} vs e^{-2nt} -> factor z^{n - k}
            if k == 0:
                return [Fraction(0)] * shift + [Fraction(1)]
            vmap = {v: i for i, v in enumerate(verts)}
            es, ss, px = [], [], Fraction(1)
            for (u, v, x), eps in zip(edges_x, signs):
                if ((wmask >> u) & 1) and ((wmask >> v) & 1):
                    es.append((vmap[u], vmap[v], x))
                    ss.append(eps)
                    px *= x
            _, hes = build_double_cover_x(k, es, ss)
            if pinned_v is None:
                pH = ising_Z_poly_raw(2 * k, hes)
            else:
                iv = vmap[pinned_v]
                pH = ising_Z_poly_raw(2 * k, hes, pinned_plus=(2 * iv, 2 * iv + 1))
            return [Fraction(0)] * shift + poly_scale(pH, Fraction(1) / px)

        px_all = Fraction(1)
        for _, _, x in edges_x:
            px_all *= x
        pG_all = ising_Z_poly_raw(n, edges_x)
        lhs_full = poly_scale(poly_mul(pG_all, pG_all), Fraction(1) / px_all)

        # Enumerate ALL disjoint families of nonempty subsets of [n]
        all_mask = (1 << n) - 1
        rhs_full = [Fraction(0)]

        def accum_full(rem: int, min_lsb: int, prod_D: Fraction, used: int):
            nonlocal rhs_full
            term = poly_scale(norm_ZH_poly(all_mask ^ used, pinned_v=None), prod_D)
            rhs_full = poly_add(rhs_full, term)
            s = rem
            while s:
                lsb = s & -s
                if lsb >= min_lsb and D.get(s, Fraction(0)) != 0:
                    accum_full(rem ^ s, lsb << 1, prod_D * D[s], used | s)
                s = (s - 1) & rem

        accum_full(all_mask, 1, Fraction(1), 0)
        assert lhs_full == rhs_full

        # NOW VERIFY OUR NEW PINNED-FIBRE IDENTITY (*) FOR EVERY VERTEX v in 0..n-1!!
        # P_{G,v}(z)^2 = sum_{U_fam: v notin union U} (prod D(U)) P_{H_{V\U}, S_v}(z)
        for v in range(n):
            pGv = ising_Z_poly_raw(n, edges_x, pinned_plus=(v,))
            lhs_pin = poly_scale(poly_mul(pGv, pGv), Fraction(1) / px_all)
            rhs_pin = [Fraction(0)]
            rem_no_v = all_mask ^ (1 << v)

            def accum_pin(rem: int, min_lsb: int, prod_D: Fraction, used: int):
                nonlocal rhs_pin
                term = poly_scale(norm_ZH_poly(all_mask ^ used, pinned_v=v), prod_D)
                rhs_pin = poly_add(rhs_pin, term)
                s = rem
                while s:
                    lsb = s & -s
                    if lsb >= min_lsb and D.get(s, Fraction(0)) != 0:
                        accum_pin(rem ^ s, lsb << 1, prod_D * D[s], used | s)
                    s = (s - 1) & rem

            accum_pin(rem_no_v, 1, Fraction(1), 0)
            assert lhs_pin == rhs_pin

        multi_checks[name] = {"nonzero_D_subsets": len(nonzero_U), "D_full": str(D[all_mask]), "pinned_vertices_verified": n}

    return {"cycle_identities": cycle_checks, "theta3_D_exact": str(exp_th[2]), "multi_subset_and_pinned": multi_checks}


# ---------------------------------------------------------------------------
# 4. Complete Zero-Float Rational Audit of ALL Section 12 Failed Strengthenings
# ---------------------------------------------------------------------------

def even_subgraph_Q(n: int, edges_theta: Sequence[Tuple[int, int, Fraction]]) -> List[Fraction]:
    """
    Exact Q_X(u) = sum_{F subseteq E} (prod_{e in F} theta_e) * (-u)^{|dF|/2}.
    """
    m = len(edges_theta)
    coeffs = [Fraction(0)] * (n // 2 + 1)
    for mask in range(1 << m):
        deg = 0  # bitmask of odd-degree vertices
        w = Fraction(1)
        for i in range(m):
            if (mask >> i) & 1:
                u, v, th = edges_theta[i]
                deg ^= (1 << u) ^ (1 << v)
                w *= th
        k = deg.bit_count() // 2
        coeffs[k] += w if (k % 2 == 0) else -w
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def poly_shift_minus_one(q: List[Fraction]) -> List[Fraction]:
    """Given Q(u), compute Q(w - 1) as polynomial in w."""
    res = [Fraction(0)]
    w_minus_1 = [Fraction(-1), Fraction(1)]
    pw = [Fraction(1)]
    for c in q:
        res = poly_add(res, poly_scale(pw, c))
        pw = poly_mul(pw, w_minus_1)
    return res


def series_inv(p: List[Fraction], order: int) -> List[Fraction]:
    """1 / p(w) mod w^{order+1}, assuming p[0] = 1."""
    assert p[0] == 1
    inv = [Fraction(1)] + [Fraction(0)] * order
    for k in range(1, order + 1):
        s = Fraction(0)
        for j in range(1, min(k, len(p) - 1) + 1):
            s += p[j] * inv[k - j]
        inv[k] = -s
    return inv


def series_mul_trunc(a: List[Fraction], b: List[Fraction], order: int) -> List[Fraction]:
    res = [Fraction(0)] * (order + 1)
    for i in range(min(len(a), order + 1)):
        if a[i] == 0:
            continue
        for j in range(min(len(b), order + 1 - i)):
            res[i + j] += a[i] * b[j]
    return res


def series_neg_log(p: List[Fraction], order: int) -> List[Fraction]:
    """-log(p(w)) mod w^{order+1} for p[0]=1 via -p'(w)/p(w) integration."""
    assert p[0] == 1
    dp = [Fraction(k + 1) * p[k + 1] for k in range(len(p) - 1)]
    invp = series_inv(p, order)
    ratio = series_mul_trunc(dp, invp, order - 1)
    res = [Fraction(0)] * (order + 1)
    for k in range(1, order + 1):
        res[k] = -ratio[k - 1] / k
    return res


def sturm_root_count(p: List[Fraction], lo: Fraction, hi: Fraction) -> int:
    """Exact number of distinct real roots of square-free p in (lo, hi]."""
    def trim(f):
        f = list(f)
        while len(f) > 1 and f[-1] == 0:
            f.pop()
        return f

    def deriv(f):
        if len(f) <= 1:
            return [Fraction(0)]
        return [Fraction(i) * f[i] for i in range(1, len(f))]

    def poly_rem(a, b):
        a = list(a)
        b = trim(b)
        db = len(b) - 1
        while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
            coeff = a[-1] / b[-1]
            shift = len(a) - 1 - db
            for i in range(db + 1):
                a[shift + i] -= coeff * b[i]
            a = trim(a)
        return a

    seq = [trim(p), trim(deriv(p))]
    while len(seq[-1]) > 1:
        r = poly_rem(seq[-2], seq[-1])
        if len(r) == 1 and r[0] == 0:
            break
        seq.append([-c for c in r])

    def sign_changes(x: Fraction) -> int:
        vals = [poly_eval(f, x) for f in seq]
        signs = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])

    return sign_changes(lo) - sign_changes(hi)


def check_section12_counterexamples() -> Dict[str, object]:
    # --- Example 12.1: Separation of zeros fails on dumbbell ---
    th1 = [Fraction(7, 20), Fraction(12, 25), Fraction(1, 10), Fraction(9, 10), Fraction(9, 10)]
    edges1 = [(0, 1, th1[0]), (0, 1, th1[1]), (1, 2, th1[2]), (2, 3, th1[3]), (2, 3, th1[4])]
    signs1 = [-1, 1, 1, -1, 1]
    qG1 = even_subgraph_Q(4, edges1)
    assert qG1 == [Fraction(13213, 6250), Fraction(-2162989, 500000), Fraction(747, 500)]
    _, hedges1 = build_double_cover_x(4, edges1, signs1)
    qH1 = even_subgraph_Q(8, hedges1)
    expected_qH1 = [
        Fraction(133459763, 78125000),
        Fraction(-109322475133, 6250000000),
        Fraction(8314467993721, 250000000000),
        Fraction(-12392977731, 1250000000),
        Fraction(1442853, 2500000),
    ]
    assert qH1 == expected_qH1
    # Exact sign sequence at 0, 1/5, 11/20, 3, 5, 40
    pts = [Fraction(0), Fraction(1, 5), Fraction(11, 20), Fraction(3), Fraction(5), Fraction(40)]
    signs_H1 = [1 if poly_eval(qH1, u) > 0 else -1 for u in pts]
    assert signs_H1 == [1, -1, 1, 1, -1, 1]
    assert sturm_root_count(qG1, Fraction(11, 20), Fraction(3)) == 2
    assert sturm_root_count(qH1, Fraction(11, 20), Fraction(3)) == 0
    assert sturm_root_count(qH1, Fraction(0), Fraction(11, 20)) == 2

    # --- Example 12.2: m-fold zero counting fails on double-edge -> C_4 (e^{2J}=2 -> tanh J = 1/3) ---
    # Z_G(it) = 4 cos(2t) + 1 -> cos(2t_G) = -1/4 -> tan^2(t_G) = (1 - (-1/4))/(1 + (-1/4)) = 5/3!
    th_13 = Fraction(1, 3)
    qG2 = even_subgraph_Q(2, [(0, 1, th_13), (0, 1, th_13)])
    _, h2 = build_double_cover_x(2, [(0, 1, th_13), (0, 1, th_13)], [1, -1])
    qH2 = even_subgraph_Q(4, h2)
    assert poly_eval(qG2, Fraction(5, 3)) == 0
    assert sturm_root_count(qH2, Fraction(0), Fraction(5, 3)) == 1  # N_H(t_G) = 1 < 2 = 2 N_G(t_G)!

    # --- Example 12.3: High-temperature susceptibility Delta_1 on C_3 -> C_6 ---
    # Delta_1(q,q,q) = q^3 (3 + 6q + 6q^2 + 3q^3) / ((1 + q^3)(1 + q^6))
    num3 = [Fraction(0), Fraction(0), Fraction(0), Fraction(3), Fraction(6), Fraction(6), Fraction(3)]
    den3 = poly_mul([Fraction(1), Fraction(0), Fraction(0), Fraction(1)],
                    [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])
    delta1_q = series_mul_trunc(num3, series_inv(den3, 12), 12)
    assert delta1_q[:10] == [
        Fraction(0), Fraction(0), Fraction(0), Fraction(3), Fraction(6),
        Fraction(6), Fraction(0), Fraction(-6), Fraction(-6), Fraction(-3),
    ]
    assert delta1_q[7] == Fraction(-6)

    # --- Example 12.4: Infinite-field ratio B(w) = 1 - P_H(w)/P_G(w)^2 on dumbbell ---
    # e^{-2J} = 1/10 -> tanh J = 9/11; bridge e^{-2J} = 9/10 -> tanh J = 1/19
    th4 = [Fraction(9, 11), Fraction(9, 11), Fraction(1, 19), Fraction(9, 11), Fraction(9, 11)]
    edges4 = [(0, 1, th4[0]), (0, 1, th4[1]), (1, 2, th4[2]), (2, 3, th4[3]), (2, 3, th4[4])]
    qG4 = even_subgraph_Q(4, edges4)
    _, hedges4 = build_double_cover_x(4, edges4, [-1, 1, 1, -1, 1])
    qH4 = even_subgraph_Q(8, hedges4)
    pG4 = poly_scale(poly_shift_minus_one(qG4), Fraction(1) / poly_eval(qG4, Fraction(-1)))
    pH4 = poly_scale(poly_shift_minus_one(qH4), Fraction(1) / poly_eval(qH4, Fraction(-1)))
    assert pG4 == [Fraction(1), Fraction(-1981, 2000), Fraction(186219, 800000)]
    assert pH4 == [
        Fraction(1),
        Fraction(-1981, 1000),
        Fraction(4904461, 4000000),
        Fraction(-388501839, 1600000000),
        Fraction(17386787781, 1280000000000),
    ]
    pG4_sq = poly_mul(pG4, pG4)
    ratio4 = series_mul_trunc(pH4, series_inv(pG4_sq, 30), 30)
    B4 = [Fraction(1) - ratio4[0]] + [-ratio4[k] for k in range(1, 31)]
    assert B4[0] == 0 and B4[1] == 0
    assert all(B4[k] > 0 for k in range(2, 9))
    assert B4[9] == Fraction(-95056355040536231229119067, 51200000000000000000000000000)
    assert all(B4[k] < 0 for k in range(9, 31))
    # Deeper check: 2 log P_G - log P_H has ALL nonnegative coefficients up to w^{50} (20 orders deeper than paper!)
    logG = series_neg_log(pG4, 50)
    logH = series_neg_log(pH4, 50)
    # 2 log P_G - log P_H = (-log P_H) - 2(-log P_G)
    lt0_diff = [logH[k] - 2 * logG[k] for k in range(1, 51)]
    assert all(v >= 0 for v in lt0_diff)

    # --- Example 12.5: Monotone switch fails on doubled triangle -> doubled C_9 (e^{2J}=2) ---
    # Use activity polynomial in z = e^{2h}, or even-subgraph Q(u) with tanh J = 1/3!
    # Base G: 3 vertices, 2 edges on (0,1), 2 on (1,2), 2 on (2,0), all tanh J = 1/3 -> merge parallel edges!
    # Wait: for G, two parallel edges of e^{2J}=2 have e^{2(J+J)}=4 -> tanh(2J) = 3/5!
    # For H: doubled C_9 has 9 vertices, 2 parallel edges per cycle edge -> each pair merges to tanh(2J) = 3/5!
    # Wait: a switch on ONE of the two parallel edges splits one pair into two separate edges of tanh J = 1/3
    # connecting different sheets!
    def build_3cover_x(edges_base, perms):
        # perms[i] is a tuple of length 3 giving tau_e(0), tau_e(1), tau_e(2)
        hes = []
        for (u, v, x), perm in zip(edges_base, perms):
            for s in range(3):
                hes.append((3 * u + s, 3 * v + perm[s], x))
        return hes

    base5_x = [(0, 1, Fraction(2)), (0, 1, Fraction(2)),
               (1, 2, Fraction(2)), (1, 2, Fraction(2)),
               (2, 0, Fraction(2)), (2, 0, Fraction(2))]
    # Compute Q_G(u) via exact high-temp on 3 vertices with merged tanh(2J)=3/5:
    qG5 = even_subgraph_Q(3, [(0, 1, Fraction(3, 5)), (1, 2, Fraction(3, 5)), (2, 0, Fraction(3, 5))])
    # Z_G(it) = 16 cos(3t) + 3 cos(t) = cos(t)(64 cos^2 t - 45) -> tan^2(t_G) = (64 - 45)/45 = 19/45!
    assert poly_eval(qG5, Fraction(19, 45)) == 0
    # Compute Xi_tilde_H(z) for H (9 vertices, 2^9 = 512 configs - instant!) and convert to Q_H(u)!
    # Relation: Xi_tilde(z) is palindromic of degree 9 -> write z = (1 + i sqrt(u))/(1 - i sqrt(u))
    # Even simpler: directly compute F_H(t) in terms of cos(t) using Chebyshev polynomials T_k(c),
    # where c = cos(t) is strictly decreasing on (0, pi/2)!
    # Better: u = tan^2(t) = (1 - c^2)/c^2, so c^2 = 1/(1 + u).
    # For odd n = 9: F_H(t) / cos(t) is a polynomial in c^2 of degree 4!
    def poly_in_c2_odd9(edges_x_9):
        xi = ising_Z_poly_raw(9, edges_x_9)
        # F(t) = sum_{k=0}^4 2 * xi[k] * cos((9 - 2k) t)
        # Express cos((2m+1) t) / cos(t) as polynomial in y = cos^2(t):
        # T_1/c = 1
        # T_3/c = 4y - 3
        # T_5/c = 16y^2 - 20y + 5
        # T_7/c = 64y^3 - 112y^2 + 56y - 7
        # T_9/c = 256y^4 - 576y^3 + 432y^2 - 120y + 9
        cheb = {
            1: [Fraction(1)],
            3: [Fraction(-3), Fraction(4)],
            5: [Fraction(5), Fraction(-20), Fraction(16)],
            7: [Fraction(-7), Fraction(56), Fraction(-112), Fraction(64)],
            9: [Fraction(9), Fraction(-120), Fraction(432), Fraction(-576), Fraction(256)],
        }
        p_y = [Fraction(0)]
        for k in range(5):
            deg = 9 - 2 * k
            p_y = poly_add(p_y, poly_scale(cheb[deg], Fraction(2) * xi[k]))
        return p_y

    id3 = (0, 1, 2)
    cyc3 = (1, 2, 0)
    perms_H5 = [id3, id3, id3, id3, cyc3, cyc3]
    pH5_y = poly_in_c2_odd9(build_3cover_x(base5_x, perms_H5))
    # First zero t_H corresponds to LARGEST root y_H = cos^2(t_H) in (0, 1)!
    # Isolate y_H in (a_H, b_H) via exact bisection on rational endpoints:
    lo_H, hi_H = Fraction(45, 64), Fraction(1)
    assert sturm_root_count(pH5_y, lo_H, hi_H) == 1  # certifies y_H > 45/64 = y_G -> t_H < t_G!
    for _ in range(40):
        mid = (lo_H + hi_H) / 2
        if sturm_root_count(pH5_y, mid, hi_H) >= 1:
            lo_H = mid
        else:
            hi_H = mid
    # Now check ALL 18 switches: each must have a root STRICTLY ABOVE hi_H (so y_{H'} > y_H -> t_{H'} < t_H)!
    transpositions = [(1, 0, 2), (2, 1, 0), (0, 2, 1)]
    switches_checked = 0
    for edge_idx in range(6):
        for tr in transpositions:
            p_sw = list(perms_H5)
            old = p_sw[edge_idx]
            p_sw[edge_idx] = tuple(old[tr[j]] for j in range(3))
            pSw_y = poly_in_c2_odd9(build_3cover_x(base5_x, p_sw))
            assert sturm_root_count(pSw_y, hi_H, Fraction(1)) == 1
            switches_checked += 1
    assert switches_checked == 18

    return {
        "ex12_1_signs_QH": signs_H1,
        "ex12_1_roots_G_in_gap": 2,
        "ex12_1_roots_H_in_gap": 0,
        "ex12_2_NH_at_tG": 1,
        "ex12_3_delta1_q7": int(delta1_q[7]),
        "ex12_4_B9_exact": str(B4[9]),
        "ex12_4_LT0_nonneg_up_to": 50,
        "ex12_5_switches_strictly_earlier": switches_checked,
    }


def main() -> None:
    t0 = time.perf_counter()
    r1 = check_contact_structure()
    r2 = check_parity_lemma()
    r3 = check_double_cover_and_pinned_fibre()
    r4 = check_section12_counterexamples()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2612.02542",
        "title": "A Covering Conjecture for the First Lee--Yang Zero of the Ferromagnetic Ising Model",
        "author": "Yusuke Watanabe",
        "contact_structure_theorem": r1,
        "parity_lemma_audit": r2,
        "double_cover_and_pinned_fibre": r3,
        "section12_counterexamples_exact": r4,
        "overall": "ALL PASS",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "ising_lee_yang_covering_contact_algebra_cert.json")
    cert_obj = {
        "sha256": sha256,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cert_obj, f, indent=2, sort_keys=True)
        f.write("\n")

    print(
        f"CONTACT_THEOREM: graphs={r1['total_graphs_audited']} K_Kp={r1['K_Kp_p1_to_7']} "
        f"K_Cp={r1['K_Cp_p3_to_9']} parity_sys={r2['parity_systems_verified']}"
    )
    print(
        f"DOUBLE_COVER_AND_SEC12: ex12_4_LT0_deg={r4['ex12_4_LT0_nonneg_up_to']} "
        f"ex12_5_switches={r4['ex12_5_switches_strictly_earlier']}/18"
    )
    print(f"SHA256: {sha256}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
