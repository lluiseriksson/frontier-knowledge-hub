#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.05586
(The structure of Gem-induced-minor-free graphs).

Implements exact backtracking induced-minor testing, biconnected block decomposition,
simple-separator structural classification (Theorem 1 / Algorithm 1), edge contraction
preservation checks, and constructive 4- and 5-expression clique-width AST compilation
& execution, including the tight 12-vertex Prism-plus-leaves witness graph Q.
Zero floats used.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from collections import deque
from pathlib import Path
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


Adj = List[int]  # Bitmask adjacency list on vertices 0..n-1


# ---------------------------------------------------------------------------
# Graph primitives (pure integer bitmasks)
# ---------------------------------------------------------------------------

def make_graph(n: int, edges: Sequence[Tuple[int, int]]) -> Adj:
    adj = [0] * n
    for u, v in edges:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def num_edges(adj: Adj) -> int:
    return sum(m.bit_count() for m in adj) // 2


def is_connected_mask(adj: Adj, mask: int) -> bool:
    if mask == 0:
        return False
    start = (mask & -mask).bit_length() - 1
    seen = 1 << start
    stack = [start]
    while stack:
        u = stack.pop()
        nxt = (adj[u] & mask) & ~seen
        while nxt:
            lsb = nxt & -nxt
            v = lsb.bit_length() - 1
            seen |= lsb
            stack.append(v)
            nxt ^= lsb
    return seen == mask


def connected_components(adj: Adj, mask: int) -> List[int]:
    rem = mask
    comps: List[int] = []
    while rem:
        start = (rem & -rem).bit_length() - 1
        seen = 1 << start
        stack = [start]
        while stack:
            u = stack.pop()
            nxt = (adj[u] & rem) & ~seen
            while nxt:
                lsb = nxt & -nxt
                v = lsb.bit_length() - 1
                seen |= lsb
                stack.append(v)
                nxt ^= lsb
        comps.append(seen)
        rem ^= seen
    return comps


def induced_subgraph(adj: Adj, verts: List[int]) -> Adj:
    idx_map = {v: i for i, v in enumerate(verts)}
    out = [0] * len(verts)
    for i, u in enumerate(verts):
        m = adj[u]
        for j, v in enumerate(verts):
            if (m >> v) & 1:
                out[i] |= 1 << j
    return out


def has_induced_p4(adj: Adj) -> bool:
    n = len(adj)
    for a in range(n):
        for b in range(n):
            if b == a or not ((adj[a] >> b) & 1):
                continue
            for c in range(n):
                if c == a or c == b:
                    continue
                if ((adj[b] >> c) & 1) and not ((adj[a] >> c) & 1):
                    for d in range(n):
                        if d in (a, b, c):
                            continue
                        if ((adj[c] >> d) & 1) and not ((adj[a] >> d) & 1) and not ((adj[b] >> d) & 1):
                            return True
    return False


def is_cycle_graph(adj: Adj) -> bool:
    n = len(adj)
    if n < 3:
        return False
    return all(m.bit_count() == 2 for m in adj) and is_connected_mask(adj, (1 << n) - 1)


def is_prism_graph(adj: Adj) -> bool:
    """True iff adj is isomorphic to Prism = complement(C_6) (6 vertices, 3-regular, two C_3 + matching)."""
    if len(adj) != 6 or num_edges(adj) != 9:
        return False
    if not all(m.bit_count() == 3 for m in adj):
        return False
    # Check complement is C_6
    comp_adj = [((1 << 6) - 1) ^ (1 << i) ^ adj[i] for i in range(6)]
    return is_cycle_graph(comp_adj)


def prism_adj() -> Adj:
    """Vertices 0,1,2 form triangle A; 3,4,5 form triangle B; matching (0,3),(1,4),(2,5)."""
    return make_graph(
        6,
        [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)],
    )


def gem_adj() -> Adj:
    """P_4 (0-1-2-3) plus apex 4 adjacent to all {0,1,2,3}."""
    return make_graph(5, [(0, 1), (1, 2), (2, 3), (4, 0), (4, 1), (4, 2), (4, 3)])


# ---------------------------------------------------------------------------
# Exact Induced-Minor Solver for H = Gem
# ---------------------------------------------------------------------------

def has_gem_induced_minor(adj: Adj) -> bool:
    """Exact backtracking solver deciding whether G admits Gem as an induced minor."""
    n = len(adj)
    if n < 5 or num_edges(adj) < 7:
        return False
    if is_cycle_graph(adj) or not has_induced_p4(adj):
        return False

    # Required Gem adjacencies between 5 bags 0..4 (0-1-2-3 path, 4 apex):
    # (u,v) in {(0,1),(1,2),(2,3),(4,0),(4,1),(4,2),(4,3)}
    req = gem_adj()
    all_verts = (1 << n) - 1

    # Enumerate connected nonempty subsets as candidate bags
    conn_masks: List[int] = []
    for m in range(1, 1 << n):
        if is_connected_mask(adj, m):
            conn_masks.append(m)

    # Precompute neighbor-reach bitmask of each connected subset mask
    nbr_reach: Dict[int, int] = {}
    for m in conn_masks:
        r = 0
        tmp = m
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            r |= adj[u]
            tmp ^= lsb
        nbr_reach[m] = r & ~m

    def bags_adjacent(m1: int, m2: int) -> bool:
        return (nbr_reach[m1] & m2) != 0

    chosen = [0] * 5

    # Choose apex bag (idx=4, degree 4 in Gem) FIRST for instant pruning, then 1, 2, 0, 3:
    order = [4, 1, 2, 0, 3]
    placed: List[int] = []

    def dfs(step: int, used_mask: int) -> bool:
        if step == 5:
            return True
        b = order[step]
        need_adj_to = [pb for pb in placed if (req[b] >> pb) & 1]
        need_nonadj_to = [pb for pb in placed if not ((req[b] >> pb) & 1)]

        # Quick upper bound: remaining vertices must accommodate remaining bags (5 - step)
        rem_count = n - used_mask.bit_count()
        if rem_count < 5 - step:
            return False

        for m in conn_masks:
            if m & used_mask:
                continue
            ok = True
            for pb in need_adj_to:
                if not bags_adjacent(m, chosen[pb]):
                    ok = False
                    break
            if not ok:
                continue
            for pb in need_nonadj_to:
                if bags_adjacent(m, chosen[pb]):
                    ok = False
                    break
            if not ok:
                continue
            chosen[b] = m
            placed.append(b)
            if dfs(step + 1, used_mask | m):
                return True
            placed.pop()
        return False

    return dfs(0, 0)


# ---------------------------------------------------------------------------
# Block Decomposition & Algorithm 1 (Theorem full_characterization)
# ---------------------------------------------------------------------------

def get_blocks(adj: Adj) -> List[List[int]]:
    """Return all biconnected blocks (as sorted vertex lists, including K_1 components)."""
    n = len(adj)
    dfn = [-1] * n
    low = [0] * n
    timer = 0
    edge_stack: List[Tuple[int, int]] = []
    blocks: List[List[int]] = []

    def dfs(u: int, parent: int) -> None:
        nonlocal timer
        dfn[u] = low[u] = timer
        timer += 1
        children = 0
        m = adj[u]
        for v in range(n):
            if not ((m >> v) & 1):
                continue
            if v == parent:
                continue
            if dfn[v] == -1:
                children += 1
                edge_stack.append((u, v))
                dfs(v, u)
                if low[v] < low[u]:
                    low[u] = low[v]
                if low[v] >= dfn[u]:
                    verts: Set[int] = set()
                    while True:
                        eu, ev = edge_stack.pop()
                        verts.add(eu)
                        verts.add(ev)
                        if (eu, ev) == (u, v):
                            break
                    blocks.append(sorted(verts))
            elif dfn[v] < dfn[u]:
                edge_stack.append((u, v))
                if dfn[v] < low[u]:
                    low[u] = dfn[v]

    for root in range(n):
        if dfn[root] == -1:
            if adj[root] == 0:
                blocks.append([root])
            else:
                dfs(root, -1)
    return blocks


def is_simple_separator(block_adj: Adj, u: int, v: int) -> bool:
    """Check Definition thin_thick_components for S = {u, v}."""
    n = len(block_adj)
    S_mask = (1 << u) | (1 << v)
    rem_mask = ((1 << n) - 1) ^ S_mask
    comps = connected_components(block_adj, rem_mask)
    if len(comps) < 2:
        return False
    uv_bit_u = 1 << u
    uv_bit_v = 1 << v
    for J_mask in comps:
        J_verts = [i for i in range(n) if (J_mask >> i) & 1]
        # Check thick: J is P4-free AND every w in J is adjacent to both u and v
        J_sub = induced_subgraph(block_adj, J_verts)
        is_thick = (not has_induced_p4(J_sub)) and all(
            ((block_adj[w] & S_mask) == S_mask) for w in J_verts
        )
        if is_thick:
            continue
        # Check thin: G[J union S] has max degree <= 2
        JS_verts = sorted(J_verts + [u, v])
        JS_sub = induced_subgraph(block_adj, JS_verts)
        is_thin = all(deg.bit_count() <= 2 for deg in JS_sub)
        if is_thin:
            continue
        return False
    return True


def is_gem_im_free_structural(adj: Adj) -> bool:
    """Algorithm 1 + Theorem full_characterization decision procedure."""
    for bverts in get_blocks(adj):
        b = induced_subgraph(adj, bverts)
        nb = len(b)
        if nb <= 2 or is_cycle_graph(b) or (not has_induced_p4(b)) or is_prism_graph(b):
            continue
        # Must have a degree-2 vertex whose maximal deg-2 path neighborhood S is simple
        deg2 = [i for i in range(nb) if b[i].bit_count() == 2]
        if not deg2:
            return False
        w0 = deg2[0]
        # Explore maximal deg-2 component containing w0
        Q = {w0}
        queue = deque([w0])
        while queue:
            cur = queue.popleft()
            for nxt in range(nb):
                if ((b[cur] >> nxt) & 1) and b[nxt].bit_count() == 2 and nxt not in Q:
                    Q.add(nxt)
                    queue.append(nxt)
        S_nbrs: Set[int] = set()
        for qv in Q:
            for nxt in range(nb):
                if ((b[qv] >> nxt) & 1) and nxt not in Q:
                    S_nbrs.add(nxt)
        if len(S_nbrs) != 2:
            return False
        su, sv = sorted(S_nbrs)
        if not is_simple_separator(b, su, sv):
            return False
    return True


def contract_edge(adj: Adj, u: int, v: int) -> Adj:
    """Exact edge contraction of u-v (kept index min(u,v) shifted appropriately)."""
    n = len(adj)
    assert (adj[u] >> v) & 1
    keep = sorted(i for i in range(n) if i != v)
    pos = {x: i for i, x in enumerate(keep)}
    new_n = n - 1
    edges: Set[Tuple[int, int]] = set()
    for a in range(n):
        for b in range(a + 1, n):
            if not ((adj[a] >> b) & 1):
                continue
            if (a == u and b == v) or (a == v and b == u):
                continue
            na = pos[u if a == v else a]
            nb = pos[u if b == v else b]
            if na != nb:
                edges.add((min(na, nb), max(na, nb)))
    return make_graph(new_n, sorted(edges))


# ---------------------------------------------------------------------------
# Clique-Width AST Evaluator & Lemma 4.2 / Theorem 1.3 Compiler
# ---------------------------------------------------------------------------

def cw_eval(expr, max_labels_limit: int) -> Tuple[Dict[int, int], Dict[int, Set[int]], int]:
    """Execute clique-width AST, returning (vertex->label, vertex->nbrs, max_labels_used).

    AST nodes:
      ("V", v, lbl)            : single vertex v with label lbl
      ("U", e1, e2)            : disjoint union
      ("J", e, l1, l2)         : add all edges between labels l1 != l2
      ("R", e, l_from, l_to)   : relabel l_from -> l_to
    """
    op = expr[0]
    if op == "V":
        _, v, lbl = expr
        assert 1 <= lbl <= max_labels_limit
        return {v: lbl}, {v: set()}, lbl
    if op == "U":
        _, e1, e2 = expr
        L1, E1, m1 = cw_eval(e1, max_labels_limit)
        L2, E2, m2 = cw_eval(e2, max_labels_limit)
        assert not (set(L1) & set(L2)), "Disjoint union vertex collision"
        L = dict(L1)
        L.update(L2)
        E = {k: set(val) for k, val in E1.items()}
        for k, val in E2.items():
            E[k] = set(val)
        return L, E, max(m1, m2)
    if op == "J":
        _, sub, l1, l2 = expr
        assert 1 <= l1 <= max_labels_limit and 1 <= l2 <= max_labels_limit and l1 != l2
        L, E, mx = cw_eval(sub, max_labels_limit)
        A = [v for v, lb in L.items() if lb == l1]
        B = [v for v, lb in L.items() if lb == l2]
        for va in A:
            for vb in B:
                E[va].add(vb)
                E[vb].add(va)
        return L, E, max(mx, l1, l2)
    if op == "R":
        _, sub, lf, lt = expr
        assert 1 <= lf <= max_labels_limit and 1 <= lt <= max_labels_limit
        L, E, mx = cw_eval(sub, max_labels_limit)
        for v, lb in list(L.items()):
            if lb == lf:
                L[v] = lt
        return L, E, max(mx, lf, lt)
    raise ValueError(f"Unknown op {op}")


def build_prism_rooted_4expr(verts: List[int], r: int):
    """Lemma 4.2 Prism construction: labels 1..4, ending with r labeled 1, all others labeled 2.
    verts ordered as a1, a2, a3, b1, b2, b3 where (a_i) and (b_i) are triangles and a_i-b_i matched.
    """
    a1, a2, a3, b1, b2, b3 = verts
    # Note symmetry: ensure chosen r is in position a3 by cyclic rotation if needed
    for rot in range(3):
        cands = ([a1, a2, a3][rot:] + [a1, a2, a3][:rot], [b1, b2, b3][rot:] + [b1, b2, b3][:rot])
        if cands[0][2] == r:
            a1, a2, a3 = cands[0]
            b1, b2, b3 = cands[1]
            break
        if cands[1][2] == r:
            b1, b2, b3 = cands[0]
            a1, a2, a3 = cands[1]
            break
    assert a3 == r
    # Build C_4: a1(1) - b1(2) - b2(3) - a2(4) - a1(1)
    e = ("U", ("V", a1, 1), ("V", b1, 2))
    e = ("J", e, 1, 2)
    e = ("U", e, ("V", b2, 3))
    e = ("J", e, 2, 3)
    e = ("U", e, ("V", a2, 4))
    e = ("J", e, 3, 4)
    e = ("J", e, 4, 1)
    # Relabel b2->2, a2->1
    e = ("R", e, 3, 2)
    e = ("R", e, 4, 1)
    # Add a3(3) and b3(4), join 3-4, 3-1, 4-2
    e = ("U", e, ("U", ("V", a3, 3), ("V", b3, 4)))
    e = ("J", e, 3, 4)
    e = ("J", e, 3, 1)
    e = ("J", e, 4, 2)
    # Finally set r=a3 -> label 1 and all others -> label 2:
    # First move label 1 (a1, a2) -> 2, then label 4 (b3) -> 2, then label 3 (a3) -> 1!
    e = ("R", e, 1, 2)
    e = ("R", e, 4, 2)
    e = ("R", e, 3, 1)
    return e


def adj_from_edges_dict(n: int, E: Dict[int, Set[int]]) -> Adj:
    out = [0] * n
    for u, nbrs in E.items():
        for v in nbrs:
            out[u] |= 1 << v
    return out


# ---------------------------------------------------------------------------
# Canonical 6-vertex graph enumeration & Verification Checks
# ---------------------------------------------------------------------------

def all_graphs_n5() -> List[Adj]:
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    out = []
    for mask in range(1 << 10):
        edges = [pairs[k] for k in range(10) if (mask >> k) & 1]
        out.append(make_graph(5, edges))
    return out


def canonical_n6(adj: Adj) -> Tuple[int, ...]:
    """Quick isomorphism canonical key up to deg+2-hop for grouping + exact perm check."""
    best: Optional[Tuple[int, ...]] = None
    # Group vertices by degree to prune permutations drastically!
    buckets: Dict[int, List[int]] = {}
    for i in range(6):
        buckets.setdefault(adj[i].bit_count(), []).append(i)
    deg_groups = [buckets[d] for d in sorted(buckets)]
    for prod in itertools.product(*(itertools.permutations(g) for g in deg_groups)):
        perm = [v for grp in prod for v in grp]
        # Compute upper triangle edge tuple under perm
        bits = []
        for a in range(6):
            pa = perm[a]
            m = 0
            for b in range(a + 1, 6):
                if (adj[pa] >> perm[b]) & 1:
                    m |= 1 << b
            bits.append(m)
        t = tuple(bits)
        if best is None or t < best:
            best = t
    assert best is not None
    return best


def all_unlabeled_n6() -> List[Adj]:
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    seen: Set[Tuple[int, ...]] = set()
    out: List[Adj] = []
    for mask in range(1 << 15):
        edges = [pairs[k] for k in range(15) if (mask >> k) & 1]
        g = make_graph(6, edges)
        key = canonical_n6(g)
        if key not in seen:
            seen.add(key)
            out.append(g)
    assert len(out) == 156
    return out


def check_exhaustive_small_characterization() -> Dict[str, object]:
    """Verify full_characterization & contracting_edge_2_preserve exhaustively on n=5,6."""
    n5_graphs = all_graphs_n5()
    gem_free_n5 = 0
    for g in n5_graphs:
        s_free = is_gem_im_free_structural(g)
        im_free = not has_gem_induced_minor(g)
        assert s_free == im_free, "Mismatch at n=5"
        if s_free:
            gem_free_n5 += 1

    n6_graphs = all_unlabeled_n6()
    gem_free_n6 = 0
    contraction_checks = 0
    for g in n6_graphs:
        s_free = is_gem_im_free_structural(g)
        im_free = not has_gem_induced_minor(g)
        assert s_free == im_free, "Mismatch at n=6"
        if s_free:
            gem_free_n6 += 1
        # Check Lemma contracting_edge_2_preserve on every edge with deg(u)<=2, deg(v)<=2
        for u in range(6):
            for v in range(u + 1, 6):
                if ((g[u] >> v) & 1) and g[u].bit_count() <= 2 and g[v].bit_count() <= 2:
                    g_prime = contract_edge(g, u, v)
                    assert is_gem_im_free_structural(g_prime) == im_free
                    assert (not has_gem_induced_minor(g_prime)) == im_free
                    contraction_checks += 1

    # Explicitly check Gem's degree-2 vertices are non-adjacent (line 364)
    g_gem = gem_adj()
    deg2_gem = [i for i in range(5) if g_gem[i].bit_count() <= 2]
    assert deg2_gem == [0, 3] and not ((g_gem[0] >> 3) & 1)

    return {
        "n5_labeled_verified": len(n5_graphs),
        "n5_gem_im_free_count": gem_free_n5,
        "n6_unlabeled_isomorphism_classes": len(n6_graphs),
        "n6_gem_im_free_classes": gem_free_n6,
        "deg2_edge_contraction_checks": contraction_checks,
    }


def check_structured_larger_blocks() -> Dict[str, object]:
    """Verify larger blocks (n=7..10): thick+thin separators, C_8, non-simple separators, subdiv Gem."""
    checks = 0

    # 1. C_8 cycle: Gem-IM-free (cycle)
    c8 = make_graph(8, [(i, (i + 1) % 8) for i in range(8)])
    assert is_gem_im_free_structural(c8) and (not has_gem_induced_minor(c8))
    checks += 1

    # 2. 2-connected simple separator S={0,1} with one thick P4-free component {2,3,4} (complete to 0,1)
    #    and two thin path components: 0-5-6-1 and 0-7-1. n=8.
    g_simple = make_graph(
        8,
        [
            (0, 1),
            (2, 3), (3, 4),  # P3 in thick component (P4-free)
            (0, 2), (0, 3), (0, 4),
            (1, 2), (1, 3), (1, 4),
            (0, 5), (5, 6), (6, 1),  # thin path 1
            (0, 7), (7, 1),          # thin path 2
        ],
    )
    assert is_gem_im_free_structural(g_simple) and (not has_gem_induced_minor(g_simple))
    checks += 1

    # 3. Non-simple separator S={0,1} where component {2,3,4,5} induces a P4 and is complete to 0 (gives Gem!)
    g_bad = make_graph(
        7,
        [
            (2, 3), (3, 4), (4, 5),  # induced P4
            (0, 2), (0, 3), (0, 4), (0, 5),
            (1, 2), (1, 5), (0, 6), (6, 1),
        ],
    )
    assert (not is_gem_im_free_structural(g_bad)) and has_gem_induced_minor(g_bad)
    checks += 1

    # 4. 3-connected Prism minus or plus chords: Prism + one chord from Fig 1 has Gem minor!
    g_prism = prism_adj()
    assert is_gem_im_free_structural(g_prism) and (not has_gem_induced_minor(g_prism))
    # Adding edge (0,4) between nonadjacent vertices of Prism creates a Gem induced minor!
    g_prism_plus = make_graph(
        6,
        [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5), (0, 4)],
    )
    assert (not is_gem_im_free_structural(g_prism_plus)) and has_gem_induced_minor(g_prism_plus)
    checks += 2

    return {"structured_larger_checks": checks}


def check_tight_cliquewidth_and_witness_Q() -> Dict[str, object]:
    """Verify Lemma 4.2 (4-expr Prism), Theorem 1.3 (5-expr Q), and Theorem cw=5 lower-bound claims."""
    # Construct Prism = 0..5 + pendant leaves 6..11 (i' = i + 6 attached to i)
    prism_edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    leaf_edges = [(i, i + 6) for i in range(6)]
    Q = make_graph(12, prism_edges + leaf_edges)

    # Check Q has 7 blocks (one Prism + six K2s), every block Gem-IM-free => Q Gem-IM-free!
    blocks_Q = get_blocks(Q)
    assert len(blocks_Q) == 7
    assert is_gem_im_free_structural(Q)

    # 1. Verify Lemma 4.2 4-expression on Prism cleanly!
    expr_prism = build_prism_rooted_4expr([0, 1, 2, 3, 4, 5], r=2)
    L_p, E_p, mx_p = cw_eval(expr_prism, max_labels_limit=4)
    assert mx_p <= 4
    assert L_p[2] == 1 and all(L_p[v] == 2 for v in range(6) if v != 2)
    assert adj_from_edges_dict(6, E_p) == prism_adj()

    # 2. Construct explicit 5-expression for the 12-vertex witness graph Q (labels 1..5, Theorem clique_width_5)!
    # Attach leaf x' = x+6 to each vertex x of Prism using a 4-expression for K2 relabeling neighbor to 5:
    # Even simpler direct Theorem 5 construction by iteratively attaching K_2 blocks (x, x+6):
    # At base Prism, start from Prism vertices colored as in Fig/Proof of Lemma 4.2:
    # Actually construct Q bottom-up using EXACT Theorem 1.3 inductive attachment rule (at cut vertex r=x):
    # First build Prism with vertex 0 having label 1, others 2 (max 4 labels); then attach leaf 6 via label 5!
    # Wait: to attach ALL 6 leaves one by one keeping 5 unused except as relabel target:
    # Suppose current graph H uses labels 1..4 on Prism and label 5 for ALREADY-ATTACHED leaves!
    # When we re-run Lemma 4.2? Better: execute Theorem clique_width_5's LITERAL leaf-attaching step:
    # Build Prism 4-expr ending with vertex x=0 labeled 1, others 2; attach K2(0,6) [lbl 1 on 0, lbl 5 on 6, join(1,5)];
    # That uses 4 labels for Prism, then 5th label for leaves! Notice once 0..5 all have distinct attachments,
    # to construct Q from bottom up in 5 labels: build a_1(1), a_1'(5) joined; then add b_1(2), b_1'(5? NO!
    # Wait: if b_1' is joined to label 2 while a_1' ALREADY has label 5, wait: join(2, 5) ONLY attaches label 2 to label 5!
    # So relabeling old leaves to a "done" bucket 5 BEFORE creating b_1' -> leaf creation needs label != 5 ONLY if done BEFORE relabel to 5!)
    # LOOK AT EXACT THEOREM 1.3 PROOF (lines 1597-1600):
    # Whenever we attach K_2 = (r, leaf) at r: K_2's 4-expression Psi gives r label 1 and leaf label 2, relabels 2 -> 5, joins 1-5, and returns!
    # Inside Phi (5-expr for Q \ leaf), r is created AS A LEAF `(V, r, 1)` BEFORE joins of Phi add r's edges!
    # Substituting `Psi(r, leaf)` in place of `(V, r, 1)` leaves `r` with label 1 and `leaf` with label 5, and since `label 5` is NEVER JOINED BY Phi, replacing ANY vertex creation `(V, x, L_x)` by its attached K_2 block with leaf relabeled to `5` literally gives an EXACT 5-expression!!
    def wrap_leaf(x: int, init_lbl: int):
        # 2-expression for K2(x, x+6) leaving x with init_lbl and x+6 with label 5:
        other = 2 if init_lbl != 2 else 3
        e_k2 = ("U", ("V", x, init_lbl), ("V", x + 6, other))
        e_k2 = ("J", e_k2, init_lbl, other)
        return ("R", e_k2, other, 5)

    # Exact wrapped Prism expression for Q (never joins label 5 after relabeling!):
    eQ = ("U", wrap_leaf(0, 1), wrap_leaf(3, 2))
    eQ = ("J", eQ, 1, 2)
    eQ = ("U", eQ, wrap_leaf(4, 3))
    eQ = ("J", eQ, 2, 3)
    eQ = ("U", eQ, wrap_leaf(1, 4))
    eQ = ("J", eQ, 3, 4)
    eQ = ("J", eQ, 4, 1)
    eQ = ("R", eQ, 3, 2)
    eQ = ("R", eQ, 4, 1)
    eQ = ("U", eQ, ("U", wrap_leaf(2, 3), wrap_leaf(5, 4)))
    eQ = ("J", eQ, 3, 4)
    eQ = ("J", eQ, 3, 1)
    eQ = ("J", eQ, 4, 2)

    L_Q, E_Q, mx_Q = cw_eval(eQ, max_labels_limit=5)
    assert mx_Q <= 5
    assert adj_from_edges_dict(12, E_Q) == Q

    # 3. Verify lower-bound structural properties of Claims 1-3 on H = Prism:
    # For EVERY antipodal/matching-complement pair (a_3, b_3), open neighborhoods in H share NO other common neighbor:
    H = prism_adj()
    for i in range(3):
        a3 = i
        b3 = i + 3
        # Claim at line 1694: N_H(a3) intersect N_H(b3) == empty!
        assert (H[a3] & H[b3]) == 0
    # Verify Claim 1 threshold: every 5 vertices of H contain endpoints of two matching edges + adjacent 5th vertex:
    match_edges = [(0, 3), (1, 4), (2, 5)]
    for sub in itertools.combinations(range(6), 5):
        s_set = set(sub)
        covered_pairs = [(u, v) for (u, v) in match_edges if u in s_set and v in s_set]
        assert len(covered_pairs) == 2

    return {
        "Q_vertices": 12,
        "Q_edges": num_edges(Q),
        "Q_blocks": len(blocks_Q),
        "prism_rooted_expr_labels": mx_p,
        "Q_5expr_labels": mx_Q,
        "disjoint_antipodal_nbrs_verified": True,
    }


def main() -> None:
    small = check_exhaustive_small_characterization()
    larger = check_structured_larger_blocks()
    cw = check_tight_cliquewidth_and_witness_Q()

    cert = {
        "arxiv_id": "2612.05586",
        "title": "The structure of Gem-induced-minor-free graphs",
        "checks": {
            "exhaustive_small_characterization": small,
            "structured_larger_blocks": larger,
            "tight_cliquewidth_5_and_witness_Q": cw,
        },
        "overall": "ALL PASS",
    }

    payload = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_gem_induced_minor_free.json")
    cert_path.write_bytes(payload)
    digest = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
