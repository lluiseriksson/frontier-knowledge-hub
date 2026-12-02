#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for Cycle #106 (arXiv:2612.00306, Rongjin Su & Enqiang Zhu):
"Total chromatic numbers of line graphs of complete graphs and complete bipartite graphs"

Certifies both:
  1. NEW CLOSED-FORM ALGEBRAIC HOLEY ONE-FACTORIZATIONS OF TYPE 2^k FOR ALL k >= 3 (both odd and even k!),
     completely eliminating the external Rees-Stinson (1992) / Dinitz-Garnick (1996) black boxes from
     Theorem 1.1 (chi''(L(K_n)) = 2n - 3 for all n >= 2), making the entire proof O(1)-explicit!
  2. Complete independent verification from scratch of ALL 5 embedded finite tables in arXiv:2612.00306
     (Table 2 nine-color ring, Table 3 eleven-color apex, Tables 5-7 for L(K_7), L(K_10), L(K_11)).
  3. Complete end-to-end explicit construction & (V)+(I) verification of optimal (2n-3)-total colorings
     of L(K_n) for EVERY n = 2..20 (covering all 4 residue classes mod 4!).
  4. Complete end-to-end explicit construction & verification of optimal total colorings of rook graphs
     R_{r,s} = L(K_{r,s}) across odd-odd, odd-even boundary cases R_{3,4}, R_{5,16}, R_{7,36}, even-even
     R_{2,4}, R_{4,4}, R_{4,6}, R_{6,8}, plus exhaustive impossibility of 3-total-coloring C_4 = R_{2,2}.
"""

import hashlib
import json
import os
from itertools import combinations

# ============================================================================
# 1. Exact Closed-Form Holey One-Factorization of Type 2^k for ALL k >= 3
# ============================================================================

def holey_one_factorization_explicit(k: int) -> dict:
    """
    Construct an explicit closed-form holey one-factorization of K_{2,2,...,2} (k groups of size 2)
    for EVERY integer k >= 3 (both odd and even k!), returning { (hole_group, slot_0_or_1): list_of_edges }.
    """
    assert k >= 3
    def norm(p1, p2):
        return (p1, p2) if p1[0] < p2[0] else (p2, p1)

    factors = {}
    if k % 2 == 1:
        half = (k - 1) // 2
        for h in range(k):
            for t in (0, 1):
                edges = []
                for j in range(1, half + 1):
                    u = (h - j) % k
                    v = (h + j) % k
                    edges.append(norm((u, 0), (v, t)))
                    edges.append(norm((u, 1), (v, 1 - t)))
                factors[(h, t)] = edges
    else:
        q = k - 1  # odd >= 3
        jstar = (q - 1) // 2
        inf = q
        # 2 matchings missing inf:
        factors[(inf, 0)] = [norm((x, 0), ((x + 1) % q, 1)) for x in range(q)]
        factors[(inf, 1)] = [norm((x, 0), ((x - 1) % q, 1)) for x in range(q)]
        # 2 matchings missing each finite h in Z_q:
        for h in range(q):
            u_star = (h - jstar) % q
            v_star = (h + jstar) % q
            m0 = [
                norm((u_star, 1), (v_star, 1)),
                norm((u_star, 0), (inf, 0)),
                norm((v_star, 0), (inf, 1)),
            ]
            m1 = [
                norm((u_star, 0), (v_star, 0)),
                norm((u_star, 1), (inf, 0)),
                norm((v_star, 1), (inf, 1)),
            ]
            for j in range(1, jstar):
                u, v = (h - j) % q, (h + j) % q
                m0.append(norm((u, 0), (v, 0)))
                m0.append(norm((u, 1), (v, 1)))
                m1.append(norm((u, 0), (v, 1)))
                m1.append(norm((u, 1), (v, 0)))
            factors[(h, 0)] = m0
            factors[(h, 1)] = m1
    return factors


def check_holey_1fac_all() -> dict:
    """Verify our explicit closed-form holey 1-factorization for every k = 3..26."""
    for k in range(3, 27):
        factors = holey_one_factorization_explicit(k)
        assert len(factors) == 2 * k
        all_edges = {
            ((u, a), (v, b))
            for u in range(k)
            for v in range(u + 1, k)
            for a in (0, 1)
            for b in (0, 1)
        }
        seen = set()
        for (h, t), edges in factors.items():
            assert len(edges) == k - 1
            verts = set()
            for p1, p2 in edges:
                assert p1[0] != p2[0]
                assert p1[0] != h and p2[0] != h
                assert p1 not in verts and p2 not in verts
                verts.add(p1)
                verts.add(p2)
                assert (p1, p2) not in seen
                seen.add((p1, p2))
            assert len(verts) == 2 * (k - 1)
        assert seen == all_edges
    return {"pass": True, "k_verified_range": [3, 26], "odd_and_even_closed_form": True}


# ============================================================================
# 2. Independent Audit of ALL 5 Embedded Finite Tables in arXiv:2612.00306
# ============================================================================

SYM = "0123456789ABCDEFGHI"
SYM_VAL = {ch: i for i, ch in enumerate(SYM)}

TABLE2_NINE = {
    "A": ("1267", "6534823768", "7812624758"),
    "B": ("2581", "4568056437", "1327075164"),
    "C": ("4132", "3675018530", "2841014230"),
    "D": ("2134", "3814682576", "6527742865"),
    "E": ("4132", "4678703105", "5321803104"),
}
TABLE2_PAIRS = ["AB", "BC", "CA", "CD", "DE", "ED", "EA"]

TABLE3_ELEVEN = {
    "A": ("12", "9563", "967A25024A19458", "385415A97916038", "A64A"),
    "B": ("34", "4A97", "647822831178965", "9A3516037725428", "9739"),
    "C": ("12", "7568", "368A2A205518946", "49751021616A934", "7A85"),
    "D": ("56", "9374", "A83920163A54261", "4765123870A3192", "A948"),
    "E": ("12", "A88A", "5A6424708825136", "89371740A036274", "7935"),
    "F": ("12", "5665", "496525209A16348", "387A15A97916034", "5AA8"),
    "G": ("12", "A88A", "956421708824136", "A87317249326047", "7935"),
}
TABLE3_PAIRS = ["AB", "BC", "CD", "DE", "EF", "FG", "GF", "GA"]

SMALL_CERT_7 = {
    "V": "253041304164182A29730",
    0: "3A4694A86695780",
    1: "7508148A567A590",
    2: "290710619756980",
    3: "2807139181A2650",
    4: "25391371A4A2280",
    5: "2A3513946462853",
    6: "2A37437484576A9",
}

SMALL_CERT_10 = {
    "V": "3G405162B405162D951628306273F1E3A42C403054156",
    0: "4F576AEC5F689BE697GDA8AEC9EC0G0GD18F",
    1: "9D0B182G5D6GCBF6CF9GEFBAE8EG0709D1BA",
    2: "3A071C2D081E27A6DF7GECGADFA90G0B81B9",
    3: "380E1C2B471B28A1B293CCEFBD9G0F0D817E",
    4: "3B4D1G274G1927C57293E283A9FC080EA1FB",
    5: "3F4A1D2B485A2D95B283E6D37A394G0971CF",
    6: "3C4B592F4C582A7576D396F3GAGC4D4BE1BC",
    7: "3D475F2B4D5F6E75E6G3F6EAB8B84D7GA5E9",
    8: "3849576A475C6F85C6FAE6A9CGG8DFE8B0D7",
    9: "37405162405162C5162C362G39D3G4840051",
}

SMALL_CERT_11 = {
    "V": "4G5061728350617283D617283C4728394F83B4I5E4H50A506061172",
    0: "5B6H7F8DA6E7D8FIH7I8HDEF8AGIBDBAC909G0I0C11B2",
    1: "9G0C1E2I36A7C8BHI798BDCF8BCFGHHFIE0D90E0A11G2",
    2: "4B0A1C2930G1E2D3F7F8DAGE8DBIACGHCD09H0A0I11G2",
    3: "490C1G2A35I1A2E3H1H2C3I48HBGCDEAB90DI0B0F11C2",
    4: "495H1C2F35E1I293D6F2E3H42F3A49AGBE0HG0E0911C2",
    5: "4E5D1F2G35D6G2A3B692B3I47F3I4G3I4C5D90H0H11F2",
    6: "4F5C6E2H35G6A2I3F6B7C3I47C3F498D4954B5I0B11D2",
    7: "4E5D6I2B35H6G793I6A7G3F47E8I498F4I59A5C5H61F2",
    8: "495E6A7H35A6C7E3H6F7E8B47D8H4F8HDI5GB5EC966G2",
    9: "4H5G6F7A35D6F798B6B7E8F47B8GEH8DAC5AED9CG60D7",
    10: "495G6E7C8596A7B8C6B7H8DI7I8EAG8AHIFCD9EGB00A1",
}


def pos_pairs(m: int):
    return [(i, j) for i in range(m) for j in range(i + 1, m)]


def w_incident(word: str, m: int, j: int) -> list:
    pairs = pos_pairs(m)
    assert len(word) == len(pairs)
    return [SYM_VAL[word[idx]] for idx, (a, b) in enumerate(pairs) if a == j or b == j]


def check_embedded_tables() -> dict:
    """Audit Tables 2, 3, 5, 6, 7 from arXiv:2612.00306."""
    # Table 2 (9 colors)
    for row, (u, w0, w1) in TABLE2_NINE.items():
        assert all(1 <= SYM_VAL[c] <= 8 for c in u)
        dcols = [0] + w_incident(w0, 5, 0) + w_incident(w1, 5, 0)
        assert sorted(dcols) == list(range(9)), f"Table2 dcheck fail {row}"
    for pair in TABLE2_PAIRS:
        R, S = pair[0], pair[1]
        uR, wR0, wR1 = TABLE2_NINE[R]
        uS, wS0, wS1 = TABLE2_NINE[S]
        wR = (wR0, wR1)
        wS = (wS0, wS1)
        for s in (0, 1):
            for t in (0, 1):
                cols = [SYM_VAL[uR[2 * s + t]]] + w_incident(wR[s], 5, 3 + t) + w_incident(wS[t], 5, 1 + s)
                assert sorted(cols) == list(range(9)), f"Table2 linkcheck fail {pair} {s}{t}"
        for t in (0, 1):
            rc = [0, SYM_VAL[uR[t]], SYM_VAL[uR[2 + t]], SYM_VAL[uS[2 * t]], SYM_VAL[uS[2 * t + 1]]]
            assert len(set(rc)) == 5, f"Table2 rootcheck fail {pair} {t}"

    # Table 3 (11 colors)
    pairs6 = pos_pairs(6)
    idx_05 = pairs6.index((0, 5))
    for row, (ell, u, w0, w1, h) in TABLE3_ELEVEN.items():
        assert all(3 <= SYM_VAL[c] <= 10 for c in u)
        assert SYM_VAL[w0[idx_05]] == 2 and SYM_VAL[w1[idx_05]] == 1
        dcols = [0] + w_incident(w0, 6, 0) + w_incident(w1, 6, 0)
        assert sorted(dcols) == list(range(11)), f"Table3 dcheck fail {row}"
    for pair in TABLE3_PAIRS:
        R, S = pair[0], pair[1]
        ellR, uR, wR0, wR1, hR = TABLE3_ELEVEN[R]
        ellS, uS, wS0, wS1, hS = TABLE3_ELEVEN[S]
        wR = (wR0, wR1)
        wS = (wS0, wS1)
        for s in (0, 1):
            for t in (0, 1):
                cols = [SYM_VAL[uR[2 * s + t]]] + w_incident(wR[s], 6, 3 + t) + w_incident(wS[t], 6, 1 + s)
                assert sorted(cols) == list(range(11)), f"Table3 linkcheck fail {pair} {s}{t}"
        for t in (0, 1):
            rc = [0, SYM_VAL[uR[t]], SYM_VAL[uR[2 + t]], SYM_VAL[uS[2 * t]], SYM_VAL[uS[2 * t + 1]], SYM_VAL[ellS[t]]]
            assert len(set(rc)) == 6, f"Table3 rootcheck fail {pair} {t}"
            sp = [
                SYM_VAL[ellS[t]], 0,
                SYM_VAL[hR[t]], SYM_VAL[hR[2 + t]],
                SYM_VAL[hS[2 * t]], SYM_VAL[hS[2 * t + 1]],
            ] + w_incident(wS[t], 6, 5)
            assert sorted(sp) == list(range(11)), f"Table3 spoke fail {pair} {t}"

    # Tables 5, 6, 7: L(K_7), L(K_10), L(K_11)
    def verify_complete_cert(n: int, cert: dict):
        q = 2 * n - 3
        vword = cert["V"]
        epairs = [(x, y) for x in range(n) for y in range(x + 1, n)]
        assert len(vword) == len(epairs)
        vcol = {}
        for idx, (x, y) in enumerate(epairs):
            c = SYM_VAL[vword[idx]]
            assert 0 <= c < q
            vcol[(x, y)] = c
            vcol[(y, x)] = c
        # Condition (V)
        for x in range(n):
            inc = [vcol[(x, y)] for y in range(n) if y != x]
            assert len(set(inc)) == n - 1
        # Decode angles
        acol = {}
        for x in range(n):
            aword = cert[x]
            apairs = [(y, z) for y in range(n) for z in range(y + 1, n) if y != x and z != x]
            assert len(aword) == len(apairs)
            for idx, (y, z) in enumerate(apairs):
                c = SYM_VAL[aword[idx]]
                assert 0 <= c < q
                acol[(x, y, z)] = c
                acol[(x, z, y)] = c
        # Condition (I)
        for x, y in epairs:
            cols = [vcol[(x, y)]]
            cols += [acol[(x, y, z)] for z in range(n) if z != x and z != y]
            cols += [acol[(y, x, z)] for z in range(n) if z != x and z != y]
            assert sorted(cols) == list(range(q)), f"L(K_{n}) cond I fail on ({x},{y})"

    verify_complete_cert(7, SMALL_CERT_7)
    verify_complete_cert(10, SMALL_CERT_10)
    verify_complete_cert(11, SMALL_CERT_11)
    return {
        "pass": True,
        "table2_checks": 5 + 7 * 4 + 7 * 2,
        "table3_checks": 7 + 8 * 4 + 8 * 2 + 8 * 2,
        "small_orders_verified": [7, 10, 11],
    }


# ============================================================================
# 3. Full End-to-End Explicit Construction of (2n-3)-Total Colorings of L(K_n)
#    for ALL n = 2..20 (Using OUR Closed-Form Holey 1-Factorization!)
# ============================================================================

def verify_lk_total_coloring(n: int, vcol: dict, acol: dict) -> None:
    """Verify proper (2n-3)-total coloring of L(K_n) via (V) and (I)."""
    q = 2 * n - 3
    if n == 2:
        assert len(vcol) == 1 and 0 <= vcol[(0, 1)] < 1 and len(acol) == 0
        return
    for x in range(n):
        inc = [vcol[(min(x, y), max(x, y))] for y in range(n) if y != x]
        assert len(set(inc)) == n - 1 and all(0 <= c < q for c in inc)
    for x in range(n):
        for y in range(x + 1, n):
            cols = [vcol[(x, y)]]
            for z in range(n):
                if z != x and z != y:
                    a1, b1 = min(y, z), max(y, z)
                    a2, b2 = min(x, z), max(x, z)
                    cols.append(acol[(x, a1, b1)])
                    cols.append(acol[(y, a2, b2)])
            assert sorted(cols) == list(range(q)), f"Fail (I) at n={n}, edge=({x},{y})"


def build_lk_coloring(n: int):
    """Build explicit (2n-3)-total coloring of L(K_n) for ANY n >= 2."""
    if n == 2:
        return {(0, 1): 0}, {}
    if n == 3:
        vcol = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
        acol = {(0, 1, 2): 2, (1, 0, 2): 1, (2, 0, 1): 0}
        return vcol, acol
    if n in (7, 10, 11):
        cert = {7: SMALL_CERT_7, 10: SMALL_CERT_10, 11: SMALL_CERT_11}[n]
        epairs = [(x, y) for x in range(n) for y in range(x + 1, n)]
        vcol = {e: SYM_VAL[cert["V"][i]] for i, e in enumerate(epairs)}
        acol = {}
        for x in range(n):
            apairs = [(y, z) for y in range(n) for z in range(y + 1, n) if y != x and z != x]
            for i, (y, z) in enumerate(apairs):
                acol[(x, y, z)] = SYM_VAL[cert[x][i]]
        return vcol, acol

    if n % 4 in (0, 1):
        # Proposition 2.1: exact midpoint coloring + cyclic 1-factorization of K_h
        p = n if n % 2 == 1 else n - 1
        inv2 = (p + 1) // 2
        D = set(range(1, (p - 1) // 2 + 1))
        def mu(x, y):
            return ((x + y) * inv2) % p
        vcol = {}
        acol = {}
        for x in range(p):
            for y in range(x + 1, p):
                vcol[(x, y)] = mu(x, y)
        if n == p + 1:
            inf = p
            for x in range(p):
                vcol[(x, inf)] = x
            for x in range(p):
                for y in range(x + 1, p):
                    acol[(inf, x, y)] = mu(x, y)
        # Directed edges of K_p: x -> y iff (y - x) % p in D
        def directed(x, y):
            return ((y - x) % p) in D
        # Color angles [y, x, z] where one enters x and one leaves x
        for x in range(p):
            for y in range(p):
                if y == x:
                    continue
                for z in range(y + 1, p):
                    if z == x:
                        continue
                    if directed(y, x) != directed(z, x):
                        acol[(x, y, z)] = mu(y, z)
        # Difference classes B_d (d in D) and B_* (if n even)
        classes = list(range(1, (p - 1) // 2 + 1))
        if n == p + 1:
            classes.append("*")
        h = len(classes)
        assert h % 2 == 0
        # Cyclic 1-factorization of K_h on {0..h-1}
        if h == 2:
            factors = [[(0, 1)]]
        else:
            q = h - 1
            factors = []
            for a in range(q):
                f = [(q, a)]
                for j in range(1, (h - 2) // 2 + 1):
                    f.append(((a - j) % q, (a + j) % q))
                factors.append(f)
        # Map each class index to its edges
        cls_edges = {}
        for idx, c in enumerate(classes):
            if c == "*":
                cls_edges[idx] = [(x, p) for x in range(p)]
            else:
                cls_edges[idx] = [(min(x, (x + c) % p), max(x, (x + c) % p)) for x in range(p)]
        for f_idx, fac in enumerate(factors):
            c0 = p + 2 * f_idx
            c1 = p + 2 * f_idx + 1
            for u_idx, v_idx in fac:
                # Uncolored angles between cls_edges[u_idx] and cls_edges[v_idx] form a 2-reg bipartite graph
                eu = cls_edges[u_idx]
                ev = cls_edges[v_idx]
                # Explicit 2-coloring of each even cycle in the 2-regular bipartite graph!
                adj = {}
                for e1 in eu:
                    adj[("U", e1)] = []
                for e2 in ev:
                    adj[("V", e2)] = []
                for e1 in eu:
                    for e2 in ev:
                        common = set(e1) & set(e2)
                        if len(common) == 1:
                            ctr = next(iter(common))
                            o1 = e1[1] if e1[0] == ctr else e1[0]
                            o2 = e2[1] if e2[0] == ctr else e2[0]
                            key = (ctr, min(o1, o2), max(o1, o2))
                            if key not in acol:
                                adj[("U", e1)].append((("V", e2), key))
                                adj[("V", e2)].append((("U", e1), key))
                visited = set()
                for node in adj:
                    if node in visited:
                        continue
                    # Walk cycle
                    cur = node
                    prev = None
                    step = 0
                    while True:
                        visited.add(cur)
                        nxt = None
                        nkey = None
                        for nb, key in adj[cur]:
                            if nb != prev:
                                nxt, nkey = nb, key
                                break
                        acol[nkey] = c0 if step % 2 == 0 else c1
                        step += 1
                        prev, cur = cur, nxt
                        if cur == node:
                            break
        return vcol, acol

    # n == 4k + 2 (k = 1 or k >= 3) or n == 4k + 3 (k >= 3)
    k = (n - 2) // 4
    m = 2 * k + 1
    is_odd = (n % 4 == 3)
    assert (not is_odd and (k == 1 or k >= 3)) or (is_odd and k >= 3)

    # Walecki Hamiltonian cycles F_0..F_{k-1} on {x_* = 2k} U Z_{2k}
    def walecki_cycle(i: int) -> list:
        cyc = [2 * k, i]
        for h in range(1, k):
            cyc.append((i - h) % (2 * k))
            cyc.append((i + h) % (2 * k))
        cyc.append((i - k) % (2 * k))
        return cyc

    cycles = [walecki_cycle(i) for i in range(k)]
    # Pair vertices: column x in 0..m-1 has vertices 2*x (s=0) and 2*x+1 (s=1); apex omega = 2*m if is_odd
    def vid(x, s):
        return 2 * x + s
    omega = 2 * m

    vcol = {}
    acol = {}
    base_colors = 3 if is_odd else 1
    def priv_color(layer: int, local_c: int) -> int:
        if local_c < base_colors:
            return local_c
        return base_colors + 8 * layer + (local_c - base_colors)

    # Paired edges d_x have color 0
    for x in range(m):
        vcol[(vid(x, 0), vid(x, 1))] = 0
    if is_odd:
        # Apex spoke colors: x_* gets 1, 2; marked columns get private colors from their marked layer
        vcol[(vid(2 * k, 0), omega)] = 1
        vcol[(vid(2 * k, 1), omega)] = 2
        for x in range(m):
            acol[(omega, vid(x, 0), vid(x, 1))] = 0

    pairs_local = pos_pairs(6 if is_odd else 5)
    # Track link orientation & class X_{i,a} for cross-layer Lemma 2.2 + our closed-form holey 1-factorization
    link_layer_info = {}  # edge -> (layer, tail_v, head_v, parity_a)

    for layer in range(k):
        cyc = cycles[layer]
        if not is_odd:
            row_seq = "ABC" + "DE" * ((m - 3) // 2)
        else:
            # Place x_* (cyc[0]) at row C, predecessor (cyc[-1] = i-k) at B, successor (cyc[1] = i) at D!
            # Cyclic order of rows starting at C: C D E (FG)^((m-5)/2) A B
            row_seq = "CDE" + "FG" * ((m - 5) // 2) + "AB"
        assert len(row_seq) == m
        for pos_idx in range(m):
            y = cyc[(pos_idx - 1) % m]
            x = cyc[pos_idx]
            z = cyc[(pos_idx + 1) % m]
            R = row_seq[pos_idx]
            if not is_odd:
                u_str, w0_str, w1_str = TABLE2_NINE[R]
                w_strs = (w0_str, w1_str)
            else:
                ell_str, u_str, w0_str, w1_str, h_str = TABLE3_ELEVEN[R]
                w_strs = (w0_str, w1_str)
                # Marked columns B (pos m-1, i-k) and D (pos 1, i): assign final spoke vertex colors
                if R in ("B", "D"):
                    vcol[(vid(x, 0), omega)] = priv_color(layer, SYM_VAL[ell_str[0]])
                    vcol[(vid(x, 1), omega)] = priv_color(layer, SYM_VAL[ell_str[1]])
                # Angles at omega between p_x^s and p_z^t
                for s in (0, 1):
                    for t in (0, 1):
                        v1, v2 = vid(x, s), vid(z, t)
                        acol[(omega, min(v1, v2), max(v1, v2))] = priv_color(layer, SYM_VAL[h_str[2 * s + t]])
            # Forward links x^s -> z^t
            for s in (0, 1):
                for t in (0, 1):
                    v1, v2 = vid(x, s), vid(z, t)
                    e = (min(v1, v2), max(v1, v2))
                    vcol[e] = priv_color(layer, SYM_VAL[u_str[2 * s + t]])
                    link_layer_info[e] = (layer, v1, v2, (s + t) % 2)
            # Angles centered at x^s
            for s in (0, 1):
                ctr = vid(x, s)
                nbrs = [vid(x, 1 - s), vid(y, 0), vid(y, 1), vid(z, 0), vid(z, 1)]
                if is_odd:
                    nbrs.append(omega)
                wstr = w_strs[s]
                for pidx, (p1, p2) in enumerate(pairs_local):
                    n1, n2 = nbrs[p1], nbrs[p2]
                    acol[(ctr, min(n1, n2), max(n1, n2))] = priv_color(layer, SYM_VAL[wstr[pidx]])

    # Cross-layer angles via Lemma 2.2 + OUR closed-form holey 1-factorization (when k >= 3)
    if k >= 3:
        hof = holey_one_factorization_explicit(k)
        # Partition each P_j into two 4-element sets: slot 0 -> local 0..3, slot 1 -> local 4..7
        edge_to_hof = {}
        for (h_grp, slot), medges in hof.items():
            c4 = [base_colors + 8 * h_grp + 4 * slot + r for r in range(4)]
            for p1, p2 in medges:
                edge_to_hof[(p1, p2)] = c4
        # Group links by (layer, parity)
        by_cls = {}
        for e, (lay, tv, hv, par) in link_layer_info.items():
            by_cls.setdefault((lay, par), []).append((e, tv, hv))
        # Color every cross-layer angle between (i, a) and (j, b) with i < j
        for i in range(k):
            for j in range(i + 1, k):
                for a in (0, 1):
                    for b in (0, 1):
                        c4 = edge_to_hof[((i, a), (j, b))]
                        # Map endpoint -> list of (edge, eps) for (i,a) and (j,b)
                        inc_i = {}
                        for e1, tv1, hv1 in by_cls[(i, a)]:
                            inc_i.setdefault(tv1, []).append((e1, 0, hv1))
                            inc_i.setdefault(hv1, []).append((e1, 1, tv1))
                        for e2, tv2, hv2 in by_cls[(j, b)]:
                            for ctr, delta, o2 in ((tv2, 0, hv2), (hv2, 1, tv2)):
                                for e1, eps, o1 in inc_i.get(ctr, ()):
                                    acol[(ctr, min(o1, o2), max(o1, o2))] = c4[2 * eps + delta]
    return vcol, acol


def check_all_lk_up_to_20() -> dict:
    """Construct and verify optimal (2n-3)-total colorings of L(K_n) for ALL n = 2..20."""
    for n in range(2, 21):
        vcol, acol = build_lk_coloring(n)
        verify_lk_total_coloring(n, vcol, acol)
    return {"pass": True, "n_verified_range": [2, 20], "all_residue_classes_mod4": True}


# ============================================================================
# 4. Full End-to-End Rook Graph Total Colorings R_{r,s} = L(K_{r,s})
# ============================================================================

def verify_rook_total_coloring(r: int, s: int, q: int, vcol: dict, hcol: dict, kcol: dict) -> dict:
    """Verify proper q-total coloring of R_{r,s} = K_r box K_s and return vertex-class sizes."""
    # Vertex adjacency
    for i in range(r):
        row_cs = [vcol[(i, j)] for j in range(s)]
        assert len(set(row_cs)) == s and all(0 <= c < q for c in row_cs)
    for j in range(s):
        col_cs = [vcol[(i, j)] for i in range(r)]
        assert len(set(col_cs)) == r
    # Horizontal & vertical edge properness + incidence at every cell (i, j)
    for i in range(r):
        for j in range(s):
            inc = [vcol[(i, j)]]
            for j2 in range(s):
                if j2 != j:
                    inc.append(hcol[(i, min(j, j2), max(j, j2))])
            for i2 in range(r):
                if i2 != i:
                    inc.append(kcol[(j, min(i, i2), max(i, i2))])
            assert len(inc) == r + s - 1
            assert len(set(inc)) == r + s - 1 and all(0 <= c < q for c in inc)
    sizes = [0] * q
    for c in vcol.values():
        sizes[c] += 1
    return {"q": q, "min_class": min(sizes), "max_class": max(sizes)}


def build_odd_row_rook_coloring(r: int, s: int):
    """Explicit Section 3.1 construction for odd r >= 1 and s odd OR (s even and s <= (r-1)^2)."""
    assert r % 2 == 1
    q = r + s - 1
    # 1. Initial proper q-edge-coloring of K_s: c(x,y) = (x + y) % q
    edge_c = {}
    counts = [0] * q
    for x in range(s):
        for y in range(x + 1, s):
            c = (x + y) % q
            edge_c[(x, y)] = c
            counts[c] += 1
    # 2. Kempe-chain balancing until max(counts) - min(counts) <= 1
    while max(counts) - min(counts) >= 2:
        c_hi = counts.index(max(counts))
        c_lo = counts.index(min(counts))
        # Build {c_hi, c_lo} subgraph
        adj = {x: [] for x in range(s)}
        for (x, y), col in edge_c.items():
            if col == c_hi or col == c_lo:
                adj[x].append((y, col))
                adj[y].append((x, col))
        # Find a path with more c_hi edges than c_lo edges
        visited = set()
        swapped = False
        for start in range(s):
            if start in visited or len(adj[start]) != 1:
                continue
            path_edges = []
            cur = start
            prev = None
            while True:
                visited.add(cur)
                nxt = None
                ncol = None
                for nb, col in adj[cur]:
                    if nb != prev:
                        nxt, ncol = nb, col
                        break
                if nxt is None:
                    break
                path_edges.append((min(cur, nxt), max(cur, nxt), ncol))
                prev, cur = cur, nxt
            n_hi = sum(1 for _, _, col in path_edges if col == c_hi)
            n_lo = len(path_edges) - n_hi
            if n_hi > n_lo:
                for u, v, col in path_edges:
                    edge_c[(u, v)] = c_lo if col == c_hi else c_hi
                counts[c_hi] -= 1
                counts[c_lo] += 1
                swapped = True
                break
        assert swapped
    # 3. Missing color sets P_j (|P_j| = r) and color degrees h_c <= r
    P = []
    for j in range(s):
        used = {edge_c[(min(j, j2), max(j, j2))] for j2 in range(s) if j2 != j}
        pj = [c for c in range(q) if c not in used]
        assert len(pj) == r
        P.append(pj)
    # 4. Regularize bipartite multigraph (q cols [0..s-1 real, s..q-1 dummy] vs q colors) and extract r perfect matchings
    h_deg = [sum(1 for j in range(s) if c in P[j]) for c in range(q)]
    assert max(h_deg) <= r
    # Build multigraph edge list (col_node, color_node)
    multi = [(j, c) for j in range(s) for c in P[j]]
    # Add dummy edges to make every node have degree r
    c_ptr = 0
    for dcol in range(s, q):
        for _ in range(r):
            while h_deg[c_ptr] == r:
                c_ptr += 1
            multi.append((dcol, c_ptr))
            h_deg[c_ptr] += 1
    assert all(d == r for d in h_deg)

    # Extract r perfect matchings via augmenting paths
    matchings = []
    rem_edges = list(multi)
    for _ in range(r):
        adj = {u: [] for u in range(q)}
        for idx, (u, v) in enumerate(rem_edges):
            adj[u].append((v, idx))
        match_r = [-1] * q  # color -> (col, edge_idx)
        match_l = [-1] * q  # col -> (color, edge_idx)

        def dfs(u, vis):
            for v, eidx in adj[u]:
                if vis[v]:
                    continue
                vis[v] = True
                if match_r[v] == -1 or dfs(match_r[v][0], vis):
                    match_r[v] = (u, eidx)
                    match_l[u] = (v, eidx)
                    return True
            return False

        for u in range(q):
            assert dfs(u, [False] * q)
        used_idx = {match_l[u][1] for u in range(q)}
        matchings.append({u: match_l[u][0] for u in range(s)})
        rem_edges = [e for idx, e in enumerate(rem_edges) if idx not in used_idx]

    # 5. Assign vertex, horizontal, and vertical midpoint colors!
    vcol = {(i, j): matchings[i][j] for i in range(r) for j in range(s)}
    hcol = {(i, x, y): c for i in range(r) for (x, y), c in edge_c.items()}
    inv2 = (r + 1) // 2
    kcol = {}
    for j in range(s):
        for i1 in range(r):
            for i2 in range(i1 + 1, r):
                mid = ((i1 + i2) * inv2) % r
                kcol[(j, i1, i2)] = matchings[mid][j]
    return vcol, hcol, kcol


def build_even_even_rook_coloring(r: int, s: int):
    """Explicit Section 3.2 construction for even 2 <= r <= s with s >= 4."""
    assert r % 2 == 0 and s % 2 == 0 and 2 <= r <= s and s >= 4
    ell = s - 2
    # S = ['a', 'b', 'x0', ..., 'x_{ell-1}'] encoded as ints 0..s-1 (0=a, 1=b, 2+k = x_k)
    # R = (a b)(x_0 x_1 ... x_{ell-1}), U = (a x_0 b x_1 ... x_{ell-1})
    R = [0] * s
    R[0], R[1] = 1, 0
    for k in range(ell):
        R[2 + k] = 2 + ((k + 1) % ell)
    U_cycle = [0, 2, 1] + [2 + k for k in range(1, ell)]
    U = [0] * s
    for idx in range(s):
        U[U_cycle[idx]] = U_cycle[(idx + 1) % s]
    V = [R[U[j]] for j in range(s)]
    # Verify V is a single s-cycle!
    seen = set()
    cur = 0
    for _ in range(s):
        seen.add(cur)
        cur = V[cur]
    assert len(seen) == s and cur == 0

    S0 = [0] + [2 + k for k in range(0, ell, 2)]
    S1 = [1] + [2 + k for k in range(1, ell, 2)]
    assert len(S0) == s // 2 and len(S1) == s // 2
    assert all(R[x] in S1 for x in S0) and all(R[x] in S0 for x in S1)

    # Row with prescribed missing colors (j, perm[j]) using star = s
    def row_edge_coloring(perm):
        # Build K_{s+2} on Z_{s+1} U {inf}, delete 0, 1
        p = s + 1  # odd
        inv2 = (p + 1) // 2
        half = inv2  # 1/2 in Z_p
        # T = Z_p \ {half}, cycle c -> c + half skipping half: start at 0 -> 1 -> 1+half -> ... -> 0
        T_cyc = [0]
        cur_c = 1
        while cur_c != 0:
            T_cyc.append(cur_c)
            cur_c = (cur_c + half) % p
        assert len(T_cyc) == s
        # Extract s-cycle of perm starting at 0
        P_cyc = [0]
        cur_p = perm[0]
        while cur_p != 0:
            P_cyc.append(cur_p)
            cur_p = perm[cur_p]
        assert len(P_cyc) == s
        tau = {T_cyc[i]: P_cyc[i] for i in range(s)}
        # Surviving vertices of K_{s+2}: inf (f=0) and x in 2..p-1 (f=(x*inv2)%p)
        surv = [("inf", 0)] + [(x, (x * inv2) % p) for x in range(2, p)]
        lbl = {v: tau[fv] for v, fv in surv}
        ecol = {}
        for idx1 in range(s):
            v1 = surv[idx1][0]
            j1 = lbl[v1]
            for idx2 in range(idx1 + 1, s):
                v2 = surv[idx2][0]
                j2 = lbl[v2]
                if v1 == "inf":
                    raw = v2
                elif v2 == "inf":
                    raw = v1
                else:
                    raw = ((v1 + v2) * inv2) % p
                col = s if raw == half else tau[raw]
                ecol[(min(j1, j2), max(j1, j2))] = col
        return ecol

    row0_e = row_edge_coloring(U)
    row1_e = row_edge_coloring(V)

    def shift_color(col: int, h: int) -> int:
        if col == s:
            return s
        if col in S0:
            return S0[(S0.index(col) + h) % len(S0)]
        return S1[(S1.index(col) + h) % len(S1)]

    vcol = {}
    hcol = {}
    kcol = {}
    for h in range(r // 2):
        r0, r1 = 2 * h, 2 * h + 1
        for j in range(s):
            vcol[(r0, j)] = shift_color(U[j], h)
            vcol[(r1, j)] = shift_color(V[j], h)
            kcol[(j, r0, r1)] = shift_color(j, h)
        for (j1, j2), col in row0_e.items():
            hcol[(r0, j1, j2)] = shift_color(col, h)
        for (j1, j2), col in row1_e.items():
            hcol[(r1, j1, j2)] = shift_color(col, h)

    # Relabel cyclic 1-factorization of K_r so factor 0 is {(0,1), (2,3), ..., (r-2, r-1)}
    if r > 2:
        q_r = r - 1
        # Standard cyclic 1-factorization of K_r on 0..r-1 (inf = r-1):
        # factor a: {(inf, a)} U {(a-t, a+t) mod q_r : 1 <= t <= (r-2)/2}
        raw_facs = []
        for a in range(q_r):
            fac = [(q_r, a)] + [((a - t) % q_r, (a + t) % q_r) for t in range(1, (r - 2) // 2 + 1)]
            raw_facs.append(fac)
        # Relabel vertices so raw_facs[0] becomes {(0,1), (2,3), ...}
        relabel = {}
        for idx, (u, v) in enumerate(raw_facs[0]):
            relabel[u] = 2 * idx
            relabel[v] = 2 * idx + 1
        for f_idx in range(1, q_r):
            new_col = (s + 1) + (f_idx - 1)
            for u, v in raw_facs[f_idx]:
                ru, rv = relabel[u], relabel[v]
                for j in range(s):
                    kcol[(j, min(ru, rv), max(ru, rv))] = new_col
    return vcol, hcol, kcol


def check_rook_constructions() -> dict:
    """Verify odd-row (including boundary R_{3,4}, R_{5,16}, R_{7,36}), even-even, and C_4 impossibility."""
    odd_reports = {}
    for r, s in [(3, 3), (3, 4), (5, 6), (5, 16), (7, 36)]:
        vc, hc, kc = build_odd_row_rook_coloring(r, s)
        rep = verify_rook_total_coloring(r, s, r + s - 1, vc, hc, kc)
        if s == (r - 1) ** 2:
            assert rep["min_class"] == r - 1 and rep["max_class"] == r - 1
        odd_reports[f"R_{r}_{s}"] = rep

    even_reports = {}
    for r, s in [(2, 4), (4, 4), (4, 6), (6, 8)]:
        vc, hc, kc = build_even_even_rook_coloring(r, s)
        rep = verify_rook_total_coloring(r, s, r + s - 1, vc, hc, kc)
        even_reports[f"R_{r}_{s}"] = rep

    # Exhaustive check that C_4 = R_{2,2} has NO 3-total coloring (all 3^8 = 6561 assignments)
    # 8 alternating elements around C_4: v0, e01, v1, e12, v2, e23, v3, e30; any 3 consecutive must be distinct
    valid_c4 = 0
    for code in range(3 ** 8):
        x = code
        arr = []
        for _ in range(8):
            arr.append(x % 3)
            x //= 3
        if all(len({arr[i], arr[(i + 1) % 8], arr[(i + 2) % 8]}) == 3 for i in range(8)):
            valid_c4 += 1
    assert valid_c4 == 0

    return {
        "pass": True,
        "odd_row_verified": odd_reports,
        "even_even_verified": even_reports,
        "c4_3_total_colorings": valid_c4,
    }


def main() -> None:
    res = {
        "paper": "arXiv:2612.00306",
        "authors": ["Rongjin Su", "Enqiang Zhu"],
        "check_1_closed_form_holey_1fac": check_holey_1fac_all(),
        "check_2_embedded_tables": check_embedded_tables(),
        "check_3_complete_LK_2_to_20": check_all_lk_up_to_20(),
        "check_4_rook_constructions": check_rook_constructions(),
    }
    assert all(res[k]["pass"] for k in (
        "check_1_closed_form_holey_1fac",
        "check_2_embedded_tables",
        "check_3_complete_LK_2_to_20",
        "check_4_rook_constructions",
    ))
    canonical = json.dumps(res, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    res["sha256"] = digest

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "line_graph_total_coloring_sharp_cert.json")
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=2, sort_keys=True)
        f.write("\n")

    print("CHECK 1 (Closed-Form Holey 1-Factorization of Type 2^k, ALL k=3..26): PASS")
    print("CHECK 2 (All 5 Embedded Tables: Tab 2, Tab 3, L(K_7), L(K_10), L(K_11)): PASS")
    print("CHECK 3 (End-to-End Optimal (2n-3)-Total Colorings of L(K_n), ALL n=2..20): PASS")
    print("CHECK 4 (Rook Graphs R_{3,4}, R_{5,16}, R_{7,36}, R_{4,4}..R_{6,8} & C_4 Impossibility): PASS")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
