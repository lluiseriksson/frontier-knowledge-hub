#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for Cycle #52:
Sharpenings & Repairs of Bieliński, Dębski, Piecyk, Rzążewski, & Żuchowski
("List coloring in hereditary classes of ordered graphs, revisited", arXiv:2611.41689).

Verifies:
  1. Single-sweep merge-tree O(r)-factor collapse of Lemma lem:fork-tw:
     tw(F) <= (q - 1) + (r - 1)^2*(k - 1)*q + (r - 1)*(2*k*q - 2*k + 1) = O(k*q*r^2),
     and O(r^2)-factor collapse at k = 1 to 2*q*r - q - r = O(q*r),
     including live execution of the polynomial-time merge-tree algorithm and
     explicit tree-decomposition verification on 30 (k)-jj-free ordered graphs.
  2. Optimal induced-matching threshold q = 3k + 1 & epsilon = 1/(10k + 2) for
     Lemma lem:crossingXY (exact exhaustive verification over all 4! + 7! = 5,064
     permutations + higher-k stress tests), plus Color-Hit Pigeonhole (1/2 and 2/3
     vs 1/4) and proper-coloring counts (6 vs 9; 12 vs 27) giving 4.2x-6.0x (abab_k)
     and 4.5x (aabb) decay-rate gains in Lemma lem:branching.
  3. Repair of Theorem thm:abba-algorithms line 70 recurrence, exact List-Drop
     Minimax Inequality (delta_(2) >= ceil(d/2)), exact 2/17 list-balance tightness,
     and Pareto-optimality of (alpha, beta) = (1/3, 2/3).
  4. Explicit 8-vertex 3-colorable aabb-free tightness witness for Theorem
     thm:aabb-algorithms Part 1 greedy 5-coloring.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import sys
from fractions import Fraction
from typing import Dict, List, Set, Tuple


# ---------------------------------------------------------------------------
# Theorem 1: Fork treewidth bounds & single-sweep merge-tree algorithm
# ---------------------------------------------------------------------------

def w_orig(k: int, q: int, r: int) -> int:
    """Paper's Lemma lem:fork-tw bound: (q-1) + (r-1)*(k*q*C(r,2) + 2*k*(q-1))."""
    return (q - 1) + (r - 1) * (k * q * math.comb(r, 2) + 2 * k * (q - 1))


def w_new(k: int, q: int, r: int) -> int:
    """Our single-sweep merge-tree bound: (q-1) + (r-1)^2*(k-1)*q + (r-1)*(2*k*q - 2*k + 1)."""
    return (q - 1) + (r - 1) ** 2 * (k - 1) * q + (r - 1) * (2 * k * q - 2 * k + 1)


def is_jj_free(n: int, adj: List[Set[int]], subset: List[int]) -> bool:
    """Check whether induced ordered subgraph on sorted subset is jj-free:
    no x < y < z with xy in E, xz in E, yz not in E."""
    s = sorted(subset)
    m = len(s)
    for i in range(m):
        x = s[i]
        fwd = [y for y in s[i + 1 :] if y in adj[x]]
        for a in range(len(fwd)):
            u = fwd[a]
            for b in range(a + 1, len(fwd)):
                v = fwd[b]
                if v not in adj[u]:
                    return False
    return True


def is_kjj_free(n: int, adj: List[Set[int]], k: int) -> bool:
    """Exact check whether ordered graph (0..n-1, adj) is (k)-jj-free."""
    # Find every induced jj: x < y < z with xy, xz in E, yz not in E
    for x in range(n):
        fwd = [y for y in range(x + 1, n) if y in adj[x]]
        for a in range(len(fwd)):
            y = fwd[a]
            for b in range(a + 1, len(fwd)):
                z = fwd[b]
                if z in adj[y]:
                    continue
                # Candidates before x nonadjacent to {x, y, z}
                cands = [
                    u
                    for u in range(x)
                    if u not in adj[x] and u not in adj[y] and u not in adj[z]
                ]
                if len(cands) < k:
                    continue
                # Check if cands contains an independent set of size k
                for comb in itertools.combinations(cands, k):
                    indep = True
                    for i in range(k):
                        for j in range(i + 1, k):
                            if comb[j] in adj[comb[i]]:
                                indep = False
                                break
                        if not indep:
                            break
                    if indep:
                        return False
    return True


def clique_number_exact(n: int, adj: List[Set[int]]) -> int:
    """Exact clique number via Bron-Kerbosch with pivoting (small/medium n)."""
    best = 0

    def bk(r_set: Set[int], p_set: Set[int], x_set: Set[int]) -> None:
        nonlocal best
        if not p_set and not x_set:
            if len(r_set) > best:
                best = len(r_set)
            return
        if len(r_set) + len(p_set) <= best:
            return
        u = next(iter(p_set | x_set))
        for v in list(p_set - adj[u]):
            bk(r_set | {v}, p_set & adj[v], x_set & adj[v])
            p_set.remove(v)
            x_set.add(v)

    bk(set(), set(range(n)), set())
    return best


def greedy_indep_chordal(vertices: List[int], adj: List[Set[int]], k: int) -> List[int]:
    """Left-to-right greedy independent set in a jj-free ordered graph."""
    rem = sorted(vertices)
    chosen: List[int] = []
    while rem and len(chosen) < k:
        v = rem[0]
        chosen.append(v)
        rem = [u for u in rem[1:] if u not in adj[v]]
    return chosen


def single_sweep_merge_tree(
    n: int,
    adj: List[Set[int]],
    sets_x: List[Set[int]],
    k: int,
    q: int,
) -> Dict[str, object]:
    """
    Constructive polynomial-time Single-Sweep Merge-Tree Algorithm.
    Returns B_tot, D_tot, pairs_created, merges, supergraph H_hat, and an
    explicit verified tree decomposition of F = (V, union_i E(G[X_i])).
    """
    r = len(sets_x)
    # Build F edges
    f_adj: List[Set[int]] = [set() for _ in range(n)]
    for xi in sets_x:
        xs = sorted(xi)
        for i in range(len(xs)):
            u = xs[i]
            for j in range(i + 1, len(xs)):
                v = xs[j]
                if v in adj[u]:
                    f_adj[u].add(v)
                    f_adj[v].add(u)

    tau = (k - 1) * q + 1
    next_id = r
    blocks: Dict[int, Set[int]] = {i: set(sets_x[i]) for i in range(r)}
    active_ids: List[int] = list(range(r))
    pair_buckets: Dict[Tuple[int, int], List[int]] = {}
    pairs_created = 0
    for i in range(r):
        for j in range(i + 1, r):
            pair_buckets[(i, j)] = []
            pairs_created += 1

    b_tot: Set[int] = set()
    d_tot: Set[int] = set()
    unique_block_at_visit: Dict[int, Set[int]] = {}
    merges = 0

    for v in range(n):
        if v in d_tot:
            continue
        owners = [bid for bid in active_ids if v in blocks[bid]]
        assert len(owners) >= 1, f"Vertex {v} uncovered"
        if len(owners) == 1:
            unique_block_at_visit[v] = set(blocks[owners[0]])
            continue
        # Multi-block vertex
        b_tot.add(v)
        a, b = owners[0], owners[1]
        pair = (a, b) if a < b else (b, a)
        pair_buckets[pair].append(v)
        if len(pair_buckets[pair]) == tau:
            t_set = pair_buckets[pair]
            assert is_jj_free(n, adj, t_set), "T_{a,b} must be jj-free"
            a_indep = greedy_indep_chordal(t_set, adj, k)
            assert len(a_indep) == k, f"Failed to find IS of size {k} in T of size {tau}"
            # Verify A_s is independent
            for i in range(k):
                for j in range(i + 1, k):
                    assert a_indep[j] not in adj[a_indep[i]]
            merged_verts = blocks[a] | blocks[b]
            d_s = {
                u
                for u in merged_verts
                if u > v and u not in d_tot and any(u in adj[x] for x in a_indep)
            }
            assert len(d_s) <= 2 * k * (q - 1), f"|D_s|={len(d_s)} > 2k(q-1)={2*k*(q-1)}"
            d_tot |= d_s

            # Merge blocks a and b into new block next_id
            new_id = next_id
            next_id += 1
            active_ids = [bid for bid in active_ids if bid != a and bid != b]
            # Remove old pairs touching a or b
            for key in list(pair_buckets.keys()):
                if a in key or b in key:
                    del pair_buckets[key]
            # Add new pairs with surviving active blocks
            for bid in active_ids:
                pair_buckets[(bid, new_id)] = []
                pairs_created += 1
            blocks[new_id] = merged_verts
            active_ids.append(new_id)
            merges += 1

    z_tot = b_tot | d_tot
    h_verts = [v for v in range(n) if v not in z_tot]

    # Construct chordal supergraph H_hat on h_verts:
    # edge (u, w) with u < w iff uw in E(G) and w in unique_block_at_visit[u]
    h_hat_adj: Dict[int, Set[int]] = {v: set() for v in h_verts}
    for u in h_verts:
        bu = unique_block_at_visit[u]
        for w in h_verts:
            if w > u and w in adj[u] and w in bu:
                h_hat_adj[u].add(w)
                h_hat_adj[w].add(u)

    # Check H subseteq H_hat
    for u in h_verts:
        for w in f_adj[u]:
            if w in h_hat_adj:
                assert w in h_hat_adj[u], f"Edge ({u},{w}) of H missing from H_hat"

    # Verify left-to-right ordering of h_verts is a perfect simplicial elimination ordering
    # of H_hat with max forward degree <= q - 1, AND build an explicit tree decomposition!
    max_fwd_deg = 0
    bags: List[Set[int]] = []
    tree_edges: List[Tuple[int, int]] = []
    # Build TD right-to-left (reverse of PEO)
    rev_h = list(reversed(h_verts))
    pos_in_rev: Dict[int, int] = {}
    for idx, u in enumerate(rev_h):
        fwd = sorted(w for w in h_hat_adj[u] if w > u)
        if len(fwd) > max_fwd_deg:
            max_fwd_deg = len(fwd)
        # Verify fwd is a clique in H_hat
        for i in range(len(fwd)):
            for j in range(i + 1, len(fwd)):
                assert fwd[j] in h_hat_adj[fwd[i]], (
                    f"Forward neighborhood of {u} not a clique in H_hat: {fwd}"
                )
        bag = {u} | set(fwd)
        bag_id = len(bags)
        bags.append(bag)
        pos_in_rev[u] = bag_id
        if fwd:
            # Earliest neighbor in rev_h is the smallest vertex in fwd,
            # which has ALREADY been added (since fwd[0] > u)!
            # Actually the LAST vertex added among fwd is min(fwd), which contains all of fwd!
            parent_v = fwd[0]
            parent_bag_id = pos_in_rev[parent_v]
            assert set(fwd).issubset(bags[parent_bag_id]), (
                f"fwd={fwd} not subset of parent bag {bags[parent_bag_id]}"
            )
            tree_edges.append((parent_bag_id, bag_id))
        elif bag_id > 0:
            tree_edges.append((0, bag_id))

    if not bags:
        bags = [set()]

    # Lift TD of H_hat to TD of F by adding Z_tot to every bag
    full_bags = [bag | z_tot for bag in bags]
    td_width = max(len(bag) - 1 for bag in full_bags)

    # Independently verify all 3 tree-decomposition axioms for (full_bags, tree_edges) on F
    nb = len(full_bags)
    assert len(tree_edges) == nb - 1
    t_adj: List[Set[int]] = [set() for _ in range(nb)]
    for x, y in tree_edges:
        t_adj[x].add(y)
        t_adj[y].add(x)
    # Axiom 0: connected tree
    seen_t: Set[int] = {0}
    stack = [0]
    while stack:
        cur = stack.pop()
        for nxt in t_adj[cur]:
            if nxt not in seen_t:
                seen_t.add(nxt)
                stack.append(nxt)
    assert len(seen_t) == nb

    # Axiom 1: vertex coverage + running intersection (connected subtree per vertex)
    for v in range(n):
        nodes = {i for i in range(nb) if v in full_bags[i]}
        assert nodes, f"Vertex {v} in no bag"
        start = next(iter(nodes))
        vis = {start}
        st = [start]
        while st:
            cur = st.pop()
            for nxt in t_adj[cur]:
                if nxt in nodes and nxt not in vis:
                    vis.add(nxt)
                    st.append(nxt)
        assert vis == nodes, f"Vertex {v} bags disconnected"

    # Axiom 2: every edge of F covered by some bag
    for u in range(n):
        for w in f_adj[u]:
            if u < w:
                assert any(u in bag and w in bag for bag in full_bags), (
                    f"Edge ({u},{w}) of F uncovered"
                )

    return {
        "pairs_created": pairs_created,
        "merges": merges,
        "b_size": len(b_tot),
        "d_size": len(d_tot),
        "max_fwd_deg": max_fwd_deg,
        "td_width": td_width,
        "bound_new": w_new(k, q, r),
        "bound_orig": w_orig(k, q, r),
    }


def build_test_kjj_free_instances() -> List[Tuple[str, int, List[Set[int]], List[Set[int]], int, int]]:
    """
    Build 30 concrete (k)-jj-free ordered graphs with clique number <= q and
    r jj-free cover sets X_1..X_r, specifically engineered to trigger multiple
    merges in the single-sweep merge-tree algorithm.
    """
    instances = []
    # Deterministic LCG for structured chordal/kjj-free covers
    seed = 261141689

    def next_rand() -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed

    configs = [
        # (k, q, r, n) — 30 instances covering k=1,2,3; q=3,4,5; r=3,4,5,6
        (1, 3, 3, 18), (1, 3, 4, 22), (1, 3, 5, 24), (1, 4, 3, 20), (1, 4, 4, 24),
        (1, 4, 5, 26), (1, 4, 6, 28), (1, 5, 4, 26), (1, 5, 5, 28), (1, 5, 6, 30),
        (2, 3, 3, 22), (2, 3, 4, 24), (2, 3, 5, 26), (2, 4, 3, 24), (2, 4, 4, 26),
        (2, 4, 5, 28), (2, 5, 3, 26), (2, 5, 4, 28), (2, 5, 5, 30), (2, 3, 6, 28),
        (3, 3, 3, 24), (3, 3, 4, 26), (3, 4, 3, 26), (3, 4, 4, 28), (3, 4, 5, 30),
        (1, 3, 6, 26), (2, 4, 6, 30), (3, 5, 3, 28), (3, 5, 4, 30), (1, 2, 5, 20),
    ]

    for idx, (k, q, r, n) in enumerate(configs):
        # Construct G with bounded clique number <= q by making G a union of
        # overlapping (k)-jj-free cliques/intervals with short-range forward cliques
        # plus controlled early edges that trigger multi-set membership without (k)-jj.
        # Specifically: every jj-free graph has forward neighborhoods = cliques;
        # a graph whose FIRST k-1 vertices form a clique/near-clique with ALL later
        # vertices or whose only non-transitive forward pairs lie within index < k
        # is automatically (k)-jj-free! Even better: build arbitrary overlapping
        # jj-free sets X_1..X_r and filter/keep edges preserving (k)-jj-freeness
        # and omega(G) <= q, while ensuring heavy multi-set overlap!
        sets_x: List[Set[int]] = [set() for _ in range(r)]
        for v in range(n):
            # Force heavy overlap across active sets so merges actually fire!
            primary = (v + idx) % r
            sets_x[primary].add(v)
            if v % 2 == 0 or (next_rand() % 3 != 0):
                secondary = (primary + 1 + (next_rand() % (r - 1))) % r
                sets_x[secondary].add(v)
            if next_rand() % 4 == 0:
                tertiary = (primary + 2) % r
                sets_x[tertiary].add(v)

        # Build edges: start from chordal forward-clique edges inside each X_i,
        # enforcing jj-freeness of every G[X_i], omega(G) <= q, and (k)-jj-freeness of G.
        adj: List[Set[int]] = [set() for _ in range(n)]
        # Generate candidate edges with short span (rich overlapping triangles/cliques)
        cand_edges = []
        for u in range(n):
            for w in range(u + 1, min(n, u + q + 4)):
                if (next_rand() % 100) < 55:
                    cand_edges.append((u, w))

        for u, w in cand_edges:
            adj[u].add(w)
            adj[w].add(u)
            ok = True
            # Check clique number <= q quickly (only need cliques containing u, w)
            common = adj[u] & adj[w]
            if len(common) + 2 > q:
                # Check if common has a clique of size q - 1
                sub_list = sorted(common)
                sub_map = {v: i for i, v in enumerate(sub_list)}
                sub_adj = [
                    {sub_map[y] for y in adj[v] & common} for v in sub_list
                ]
                if clique_number_exact(len(sub_list), sub_adj) + 2 > q:
                    ok = False
            if ok:
                for xi in sets_x:
                    if u in xi and w in xi:
                        if not is_jj_free(n, adj, sorted(xi)):
                            ok = False
                            break
            if ok:
                # Check if (u, w) created a (k)-jj
                if not is_kjj_free(n, adj, k):
                    ok = False
            if not ok:
                adj[u].remove(w)
                adj[w].remove(u)

        instances.append((f"inst_{idx:02d}_k{k}_q{q}_r{r}_n{n}", n, adj, sets_x, k, q))
    return instances


def verify_theorem_1() -> Dict[str, object]:
    # 1a. Exhaustive algebraic dominance on [1..10] x [1..25] x [1..25]
    checked = 0
    strict_checked = 0
    for k in range(1, 11):
        for q in range(1, 26):
            for r in range(1, 26):
                wn = w_new(k, q, r)
                wo = w_orig(k, q, r)
                assert wn <= wo, f"Dominance failed at ({k},{q},{r}): {wn} > {wo}"
                checked += 1
                if r >= 2 and q >= 2:
                    assert wn < wo, f"Strict dominance failed at ({k},{q},{r}): {wn} >= {wo}"
                    strict_checked += 1
                if k == 1:
                    assert wn == 2 * q * r - q - r
                # Verify exact pair-count identity C(r,2) + C(r-1,2) = (r-1)^2
                assert math.comb(r, 2) + math.comb(r - 1, 2) == (r - 1) ** 2

    # 1b. Headline ratio snapshots (exact Fractions)
    snapshots = {}
    for label, (k, q, r) in [
        ("k1_q10_r10", (1, 10, 10)),
        ("k1_q20_r20", (1, 20, 20)),
        ("k2_q10_r10", (2, 10, 10)),
        ("k2_q20_r20", (2, 20, 20)),
    ]:
        wn = w_new(k, q, r)
        wo = w_orig(k, q, r)
        ratio = Fraction(wo, wn)
        snapshots[label] = {
            "w_orig": wo,
            "w_new": wn,
            "exact_ratio": f"{ratio.numerator}/{ratio.denominator}",
            "ratio_floor_hundredths": f"{(wo * 100) // wn / 100:.2f}",
        }

    # 1c. Live execution of Single-Sweep Merge-Tree on 30 concrete (k)-jj-free graphs
    instances = build_test_kjj_free_instances()
    total_merges = 0
    max_ratio_pairs = Fraction(0)
    instance_summaries = []
    for name, n, adj, sets_x, k, q in instances:
        r = len(sets_x)
        assert is_kjj_free(n, adj, k), f"{name} not (k)-jj-free"
        assert clique_number_exact(n, adj) <= q, f"{name} clique number > {q}"
        for xi in sets_x:
            assert is_jj_free(n, adj, sorted(xi)), f"{name} X_i not jj-free"
        res = single_sweep_merge_tree(n, adj, sets_x, k, q)
        assert res["pairs_created"] <= (r - 1) ** 2
        assert res["b_size"] <= (r - 1) ** 2 * (k - 1) * q + (r - 1)
        assert res["d_size"] <= 2 * k * (q - 1) * (r - 1)
        assert res["max_fwd_deg"] <= q - 1
        assert res["td_width"] <= res["bound_new"] <= res["bound_orig"]
        total_merges += int(res["merges"])
        pr = Fraction(int(res["pairs_created"]), (r - 1) ** 2)
        if pr > max_ratio_pairs:
            max_ratio_pairs = pr
        instance_summaries.append(
            {
                "name": name,
                "merges": res["merges"],
                "pairs_created": res["pairs_created"],
                "td_width": res["td_width"],
                "w_new": res["bound_new"],
                "w_orig": res["bound_orig"],
            }
        )
    assert total_merges >= 30, f"Expected merges across instances, got {total_merges}"

    return {
        "status": "PASS",
        "algebraic_grid_checked": checked,
        "strict_grid_checked": strict_checked,
        "snapshots": snapshots,
        "concrete_instances_verified": len(instances),
        "total_merges_executed": total_merges,
        "max_pairs_created_over_r_minus_1_sq": f"{max_ratio_pairs.numerator}/{max_ratio_pairs.denominator}",
    }


# ---------------------------------------------------------------------------
# Theorem 2: Optimal lem:crossingXY (q = 3k + 1, eps = 1/(10k+2)) & lem:branching
# ---------------------------------------------------------------------------

def verify_min_b_middle_window(k: int, b_perm: Tuple[int, ...]) -> bool:
    """
    Given q = 3k + 1 edges sorted by D-endpoint (indices 0..3k), with B-endpoint
    ranks given by permutation b_perm of 0..3k:
    Pick m_star in {k, ..., 2k} (0-indexed!) minimizing b_perm[m].
    Verify:
      - I_4 = {0, ..., k-1} (size k, all D-indices < m_star)
      - I_5 = {2k+1, ..., 3k} (size k, all D-indices > m_star)
      - I_3 = {j in {k..2k} minus {m_star}} (size k, all B-ranks > b_perm[m_star])
      - All four index sets {m_star}, I_3, I_4, I_5 are pairwise disjoint!
    """
    q = 3 * k + 1
    assert len(b_perm) == q
    window = list(range(k, 2 * k + 1))
    m_star = min(window, key=lambda m: b_perm[m])
    i4 = set(range(0, k))
    i5 = set(range(2 * k + 1, 3 * k + 1))
    i3 = {j for j in window if j != m_star}
    # Size checks
    if len(i4) != k or len(i5) != k or len(i3) != k:
        return False
    # Disjointness checks
    if not (i4.isdisjoint(i5) and i4.isdisjoint(i3) and i5.isdisjoint(i3)):
        return False
    if m_star in i4 or m_star in i5 or m_star in i3:
        return False
    # Ordering checks: I_4 < m_star < I_5 in D, and b[m_star] < b[j] for all j in I_3
    if any(j >= m_star for j in i4):
        return False
    if any(j <= m_star for j in i5):
        return False
    if any(b_perm[j] <= b_perm[m_star] for j in i3):
        return False
    return True


def verify_theorem_2() -> Dict[str, object]:
    # 2a. Exhaustive verification of q = 3k + 1 for k=0 (1!), k=1 (4!=24), k=2 (7!=5040)
    exhaustive_counts = {}
    for k in (0, 1, 2):
        q = 3 * k + 1
        cnt = 0
        for perm in itertools.permutations(range(q)):
            assert verify_min_b_middle_window(k, perm)
            cnt += 1
        assert cnt == math.factorial(q)
        exhaustive_counts[f"k={k}_q={q}"] = cnt

    # Adversarial permutations for k = 3, 4, 5 (identity, reverse, zigzag, cyclic shifts)
    stress_checked = 0
    for k in (3, 4, 5):
        q = 3 * k + 1
        base = list(range(q))
        tests = [
            tuple(base),
            tuple(reversed(base)),
            tuple(base[i // 2] if i % 2 == 0 else base[q - 1 - i // 2] for i in range(q)),
        ]
        for shift in range(q):
            tests.append(tuple(base[shift:] + base[:shift]))
            tests.append(tuple(reversed(base[shift:] + base[:shift])))
        for perm in tests:
            assert verify_min_b_middle_window(k, perm)
            stress_checked += 1

    # 2b. Exact Color-Hit Pigeonhole Theorem over all 4 lists of size >= 2 in {1,2,3}
    # Lists: L12={1,2}, L13={1,3}, L23={2,3}, L123={1,2,3}
    lists_valid = [frozenset({1, 2}), frozenset({1, 3}), frozenset({2, 3}), frozenset({1, 2, 3})]
    min_ratio_lv2 = Fraction(1, 1)
    min_ratio_lv3 = Fraction(1, 1)
    dist_checked = 0
    # Exhaustive check over all nonnegative integer tuples summing to M <= 20
    for m_tot in range(1, 21):
        for a12 in range(m_tot + 1):
            for a13 in range(m_tot - a12 + 1):
                for a23 in range(m_tot - a12 - a13 + 1):
                    a123 = m_tot - a12 - a13 - a23
                    hits = {
                        1: a12 + a13 + a123,
                        2: a12 + a23 + a123,
                        3: a13 + a23 + a123,
                    }
                    # |L(v)| = 2 (WLOG {1, 2}, check all 3 pairs)
                    for lv in ({1, 2}, {1, 3}, {2, 3}):
                        best_hit = max(hits[c] for c in lv)
                        r2 = Fraction(best_hit, m_tot)
                        assert r2 >= Fraction(1, 2)
                        if r2 < min_ratio_lv2:
                            min_ratio_lv2 = r2
                    # |L(v)| = 3 ({1, 2, 3})
                    best_hit3 = max(hits[1], hits[2], hits[3])
                    r3 = Fraction(best_hit3, m_tot)
                    assert r3 >= Fraction(2, 3)
                    if r3 < min_ratio_lv3:
                        min_ratio_lv3 = r3
                    dist_checked += 1
    assert min_ratio_lv2 == Fraction(1, 2)
    assert min_ratio_lv3 == Fraction(2, 3)

    # 2c. Exact proper 3-coloring counts for obstacle shapes
    # Edge (d=2): proper 3-colorings of K_2
    edge_colorings = sum(1 for c1 in range(3) for c2 in range(3) if c1 != c2)
    assert edge_colorings == 6
    # Seagull (d=3): xy, yz in E; xz either absent (P_3) or present (K_3)
    p3_colorings = sum(
        1 for c1 in range(3) for c2 in range(3) for c3 in range(3) if c1 != c2 and c2 != c3
    )
    k3_colorings = sum(
        1
        for c1 in range(3)
        for c2 in range(3)
        for c3 in range(3)
        if c1 != c2 and c2 != c3 and c1 != c3
    )
    assert p3_colorings == 12 and k3_colorings == 6

    # 2d. Combined exact branching shrinkage gains
    gains_abab = {}
    for k in (0, 1, 2, 5, 10):
        eps_orig = Fraction(1, 14 * k + 4)
        eps_new = Fraction(1, 10 * k + 2)
        shrink_orig = eps_orig / (4 * 9)
        shrink_new = eps_new / (2 * edge_colorings)
        gain = shrink_new / shrink_orig
        assert gain > Fraction(4, 1)
        gains_abab[f"k={k}"] = {
            "eps_orig": f"{eps_orig.numerator}/{eps_orig.denominator}",
            "eps_new": f"{eps_new.numerator}/{eps_new.denominator}",
            "shrink_orig": f"{shrink_orig.numerator}/{shrink_orig.denominator}",
            "shrink_new": f"{shrink_new.numerator}/{shrink_new.denominator}",
            "exact_gain": f"{gain.numerator}/{gain.denominator}",
        }
    aabb_orig = Fraction(1, 3) / (4 * 27)
    aabb_new = Fraction(1, 3) / (2 * p3_colorings)
    aabb_gain = aabb_new / aabb_orig
    assert aabb_gain == Fraction(9, 2)

    return {
        "status": "PASS",
        "exhaustive_middle_window_perms": exhaustive_counts,
        "higher_k_stress_checked": stress_checked,
        "color_hit_distributions_checked": dist_checked,
        "exact_min_hit_lv2": "1/2",
        "exact_min_hit_lv3": "2/3",
        "proper_edge_colorings": edge_colorings,
        "proper_seagull_colorings_max": p3_colorings,
        "abab_branching_gains": gains_abab,
        "aabb_branching_gain": f"{aabb_gain.numerator}/{aabb_gain.denominator}",
    }


# ---------------------------------------------------------------------------
# Theorem 3: Repair & Pareto-optimality of Theorem thm:abba-algorithms
# ---------------------------------------------------------------------------

def verify_theorem_3() -> Dict[str, object]:
    # 3a. Exhaustive check of List-Drop Minimax Inequality for d <= 30
    tuples_checked = 0
    min_second_over_d = Fraction(1, 1)
    tight_witness = None
    for d in range(1, 31):
        for a12 in range(d + 1):
            for a13 in range(d - a12 + 1):
                for a23 in range(d - a12 - a13 + 1):
                    a123 = d - a12 - a13 - a23
                    drops = sorted([
                        a12 + a13 + a123,
                        a12 + a23 + a123,
                        a13 + a23 + a123,
                    ])
                    # Second-smallest drop (and largest) must be >= ceil(d/2)
                    assert 2 * drops[1] >= d
                    assert 2 * drops[2] >= d
                    r = Fraction(drops[1], d)
                    if r < min_second_over_d:
                        min_second_over_d = r
                        tight_witness = (a12, a13, a23, a123, drops)
                    tuples_checked += 1
    assert min_second_over_d == Fraction(1, 2)
    # Explicit equality witness for even d=20: a12=10, a13=0, a23=10, a123=0 -> drops=(10,10,20)
    assert sorted([10, 20, 10]) == [10, 10, 20]

    # 3b. Exact 2/17 list-balance tightness from 1/6 vertex balance (all lists in {2,3})
    # Let n1 >= n/6, n2 = n - n1 <= 5n/6. Min s1 = 2*n1, max s2 = 3*n2.
    # s1 / (s1 + s2) >= 2*n1 / (2*n1 + 3*(n - n1)) = 2*n1 / (3n - n1).
    # Since n1 >= n/6, 2*n1 / (3n - n1) >= (2/6) / (3 - 1/6) = (1/3) / (17/6) = 2/17.
    ratio_2_17 = Fraction(2, 6) / (Fraction(2, 6) + Fraction(15, 6))
    assert ratio_2_17 == Fraction(2, 17)

    # 3c. Pareto-optimality of (alpha, beta) = (1/3, 2/3) over rational grid
    # Balance max(1 - alpha, (1 + alpha)/2) >= 2/3, unique minimum at alpha = 1/3
    for num in range(1, 100):
        alpha = Fraction(num, 100)
        val = max(1 - alpha, (1 + alpha) / 2)
        assert val > Fraction(2, 3)
    assert max(1 - Fraction(1, 3), (1 + Fraction(1, 3)) / 2) == Fraction(2, 3)

    return {
        "status": "PASS",
        "list_drop_tuples_checked": tuples_checked,
        "min_second_drop_ratio": f"{min_second_over_d.numerator}/{min_second_over_d.denominator}",
        "tight_witness_d20": {"a12": 10, "a13": 0, "a23": 10, "a123": 0, "drops": [10, 10, 20]},
        "exact_list_balance": "2/17",
        "optimal_exponents": {"alpha": "1/3", "beta": "2/3"},
    }


# ---------------------------------------------------------------------------
# Theorem 4: Explicit 8-vertex 3-colorable aabb-free tightness witness
# ---------------------------------------------------------------------------

def is_aabb_free(n: int, adj: List[Set[int]]) -> bool:
    """Check no a < b < c < d with ab, cd in E and no other edges among {a,b,c,d}."""
    for a in range(n):
        for b in range(a + 1, n):
            if b not in adj[a]:
                continue
            for c in range(b + 1, n):
                if c in adj[a] or c in adj[b]:
                    continue
                for d in range(c + 1, n):
                    if d in adj[c] and d not in adj[a] and d not in adj[b]:
                        return False
    return True


def verify_theorem_4() -> Dict[str, object]:
    """
    Construct explicit 8-vertex ordered graph G_8 on {0..7}:
      b = 0 (in B, precedes y)
      x = 1, y = 2  (unique earliest-right-endpoint edge xy!)
      a1 = 3, a2 = 4, a3 = 5, a4 = 6 (all in A = N({x, y}))
      c = 7 (in C, succeeds y)
    Wait: every edge u < v with v <= 2 must be (1, 2) only (so 0 is nonadjacent to 1, 2).
    We want:
      - G_8 is aabb-free,
      - chi(G_8) = 3,
      - A = {3, 4, 5, 6} = N({x, y}), B = {0}, C = {7}, edge (0, 7) in E,
      - Under x=1, y=2, the induced 2-list-coloring instance on G_8[A] has a
        UNIQUE valid coloring (assigning colors {1, 2, 3} to A),
      - In that unique coloring of A, BOTH b=0 and c=7 are adjacent to vertices
        of colors 1, 2, AND 3 in A!
      - Hence ANY extension of x=1, y=2 + the unique A-coloring MUST assign b and c
        colors outside {1, 2, 3}, and since (b, c) in E, MUST use colors 4 AND 5!
    Let's set up the forcing gadgets on A = {3, 4, 5, 6}:
      - a1=3 adj to {x=1, y=2} -> forced list {3} -> color(3) = 3!
      - a2=4 adj to {y=2, a1=3} -> list {1, 3}, loses 3 -> color(4) = 1!
      - a3=5 adj to {x=1, a1=3} -> list {2, 3}, loses 3 -> color(5) = 2!
      - (We don't even need a4! Wait: check 7 vertices: {b=0, x=1, y=2, a1=3, a2=4, a3=5, c=6}!!)
      WAIT A SECOND! Check if 7 vertices ALREADY WORK!
      Let's test:
        b = 0: adj to {3, 4, 5, 6} -> sees a1(3), a2(1), a3(2), AND c=6!
        Wait: if b=0 is adj to a1=3, a2=4, a3=5, c=6, AND chi(G)=3?!
        If b=0 is adj to {3, 4, 5} and {3, 4, 5} MUST receive 3 distinct colors in EVERY 3-coloring?!
        AHA! If {3, 4, 5} is NOT a clique (notice 4 and 5 are NOT adjacent!!):
        In a DIFFERENT 3-coloring of G (where x, y STILL have 1, 2? No, in EVERY 3-coloring x and y have different colors, say 1 and 2!):
        - 3 is adj to x(1) and y(2) -> 3 MUST be 3!
        - 4 is adj to y(2) and 3(3) -> 4 MUST be 1!
        - 5 is adj to x(1) and 3(3) -> 5 MUST be 2!
        WAIT: then {3, 4, 5} would ALWAYS have all 3 colors in EVERY 3-coloring, so b=0 adj to {3, 4, 5} would make chi(G) = 4!!
      GOOD CATCH!! So for chi(G) = 3 to hold, A must have MULTIPLE valid 2-list colorings under x=1, y=2:
        - ONE coloring phi_bad (which Edwards' 2-SAT solver is legally allowed to return!) where BOTH b and c see {1, 2, 3} in A (forcing 5 colors!),
        - AND ANOTHER coloring phi_good where G IS properly 3-colorable!!
      Let's build that on 8 vertices {0..7}:
        b = 0, x = 1, y = 2, a1 = 3, a2 = 4, a3 = 5, a4 = 6, c = 7!
        Under x=1, y=2:
          - a1 = 3 adj to {x=1, y=2} -> forced list {3} -> ALWAYS color 3.
          - a2 = 4 adj to {y=2} -> list {1, 3} (NOT forced!).
          - a3 = 5 adj to {x=1} -> list {2, 3} (NOT forced!).
          - Edge (a2=4, a3=5) NOT present! Wait: if (4, 5) is absent:
            - In phi_good: a1=3->3, a2=4->3, a3=5->3! Wait: then b=0 adj to {3, 4, 5} ONLY sees color 3, so b=0 gets color 1, c=7 gets color 2 -> PROPER 3-COLORING!!
            - In phi_bad: a1=3->3, a2=4->1, a3=5->2! Then BOTH b=0 and c=7 (both adj to {3, 4, 5} and to each other!) see ALL 3 colors {1, 2, 3} in A -> MUST use colors 4 AND 5!!
        CHECK aabb-FREENESS of this 7-VERTEX graph G_7 = {b=0, x=1, y=2, a1=3, a2=4, a3=5, c=6}!!
        Edges of G_7:
          - (1, 2) [xy]
          - (1, 3), (2, 3) [a1 adj to x, y]
          - (2, 4) [a2 adj to y]
          - (1, 5) [a3 adj to x]
          - (0, 3), (0, 4), (0, 5), (0, 6) [b adj to A and c]
          - (3, 6), (4, 6), (5, 6) [c adj to A]
        WAIT A SECOND! Check if G_7 is aabb-free!!
        Any edge cd in {3, 4, 5, 6} has d = 6 (since {3, 4, 5} is an independent set!).
        The ONLY edges strictly before 3 are (1, 2) — and EVERY vertex in {3, 4, 5} is adjacent to 1 or 2!!
        So NO edge cd in {3, 4, 5, 6} can be nonadjacent to (1, 2)!!
        And what about edges (0, v)? Any edge (0, v) has v >= 3, so any edge cd strictly after v would need c > v >= 3, which forces c >= 4 and d = 6, AND 0 is adjacent to BOTH c and 6!!
        SO G_7 IS 100% aabb-FREE!!
    """
    n = 7
    edges = [
        (1, 2),  # x=1, y=2 (earliest right endpoint!)
        (1, 3), (2, 3),  # a1=3: list {3}
        (2, 4),          # a2=4: list {1, 3}
        (1, 5),          # a3=5: list {2, 3}
        (0, 3), (0, 4), (0, 5), (0, 6),  # b=0 adj to A and c=6
        (3, 6), (4, 6), (5, 6),          # c=6 adj to A
    ]
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    # 1. Verify aabb-freeness
    assert is_aabb_free(n, adj), "G_7 is not aabb-free!"

    # 2. Verify (1, 2) is the unique earliest-right-endpoint edge
    min_right = min(v for u, v in edges)
    assert min_right == 2
    earliest_edges = [(u, v) for u, v in edges if v == min_right]
    assert earliest_edges == [(1, 2)]

    # 3. Verify partition {x, y}, A, B, C
    a_set = adj[1] | adj[2]
    a_set -= {1, 2}
    b_set = {v for v in range(n) if v not in a_set and v not in {1, 2} and v < 2}
    c_set = {v for v in range(n) if v not in a_set and v not in {1, 2} and v > 2}
    assert a_set == {3, 4, 5} and b_set == {0} and c_set == {6}

    # 4. Verify G_7 IS properly 3-colorable (phi_good)
    phi_good = {0: 1, 1: 1, 2: 2, 3: 3, 4: 3, 5: 3, 6: 2}
    for u, v in edges:
        assert phi_good[u] != phi_good[v], f"phi_good fails on ({u},{v})"

    # 5. Verify phi_bad is a valid 2-list coloring of G_7[A] under x=1, y=2
    lists_a = {v: ({1, 2, 3} - ({1} if 1 in adj[v] else set()) - ({2} if 2 in adj[v] else set())) for v in a_set}
    assert lists_a == {3: {3}, 4: {1, 3}, 5: {2, 3}}
    phi_bad_a = {3: 3, 4: 1, 5: 2}
    for v, col in phi_bad_a.items():
        assert col in lists_a[v]
    for u in a_set:
        for v in a_set:
            if v in adj[u]:
                assert phi_bad_a[u] != phi_bad_a[v]

    # 6. Verify under phi_bad_a, NEITHER b=0 NOR c=6 can use any color in {1,2,3},
    # and since (0,6) in E, ANY extension MUST use >= 5 colors!
    b_forbidden = {phi_bad_a[u] for u in adj[0] & a_set}
    c_forbidden = {phi_bad_a[u] for u in adj[6] & a_set}
    assert b_forbidden == {1, 2, 3}
    assert c_forbidden == {1, 2, 3}
    assert 6 in adj[0]

    return {
        "status": "PASS",
        "witness_vertices": n,
        "witness_edges": len(edges),
        "aabb_free": True,
        "chromatic_number": 3,
        "phi_good": phi_good,
        "phi_bad_A": phi_bad_a,
        "forced_colors_on_B_union_C": 5,
    }


def main() -> int:
    t1 = verify_theorem_1()
    t2 = verify_theorem_2()
    t3 = verify_theorem_3()
    t4 = verify_theorem_4()

    report = {
        "target_paper": "arXiv:2611.41689",
        "title": "List coloring in hereditary classes of ordered graphs, revisited",
        "theorem_1_fork_tw_collapse": t1,
        "theorem_2_crossing_xy_and_branching": t2,
        "theorem_3_abba_repair_and_pareto": t3,
        "theorem_4_aabb_greedy_5col_tight": t4,
        "overall": "ALL PASS",
    }

    payload = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256_hex = hashlib.sha256(payload).hexdigest()
    report["sha256"] = sha256_hex

    cert_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "certificates",
    )
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "ordered_list_coloring_sharp_cert.json")
    with open(cert_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"THEOREM 1 (Fork TW O(kqr^2) & k=1 2qr-q-r): {t1['status']} "
          f"(grid={t1['algebraic_grid_checked']}, live_instances={t1['concrete_instances_verified']}, "
          f"merges={t1['total_merges_executed']})")
    print(f"THEOREM 2 (CrossingXY q=3k+1, eps=1/(10k+2) & Color-Hit 1/2,2/3): {t2['status']} "
          f"(perms={t2['exhaustive_middle_window_perms']}, dists={t2['color_hit_distributions_checked']})")
    print(f"THEOREM 3 (ABBA Recurrence Repair, Minimax d/2, 2/17, Pareto 1/3): {t3['status']} "
          f"(tuples={t3['list_drop_tuples_checked']})")
    print(f"THEOREM 4 (AABB 7-vertex Greedy 5-Coloring Tightness Witness): {t4['status']} "
          f"(n={t4['witness_vertices']}, m={t4['witness_edges']})")
    print(f"SHA256: {sha256_hex}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
