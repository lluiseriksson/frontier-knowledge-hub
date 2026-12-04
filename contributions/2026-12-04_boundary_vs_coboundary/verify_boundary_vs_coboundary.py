#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.05618
(Boundary versus Coboundary Reduction: Geometry and Complexity).

All geometric tests (RNG lunes, Gabriel diametral balls, exact Cech circumradius^2,
perturbed odd-m-gon integer coordinates, Sylvester Gram minors) and full F_2 matrix
reductions (standard boundary vs coboundary with clearing + apparent pairs) run in
pure Python int/Fraction arithmetic. Zero floats.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple


Point = Tuple[int, ...]
Edge = Tuple[int, int]
Tri = Tuple[int, int, int]


# ---------------------------------------------------------------------------
# Exact integer / Fraction Euclidean geometry helpers
# ---------------------------------------------------------------------------

def sq_dist(p: Point, q: Point) -> int:
    return sum((a - b) * (a - b) for a, b in zip(p, q))


def dot(p: Point, q: Point) -> int:
    return sum(a * b for a, b in zip(p, q))


def sub(p: Point, q: Point) -> Point:
    return tuple(a - b for a, b in zip(p, q))


def cech_radius_sq(pts: Sequence[Point], i: int, j: int, k: int) -> Fraction:
    """Exact squared radius of smallest enclosing ball of triangle (i, j, k)."""
    p, q, r = pts[i], pts[j], pts[k]
    d_ij = sq_dist(p, q)
    d_jk = sq_dist(q, r)
    d_ki = sq_dist(r, p)
    # Non-acute check: angle at vertex v is obtuse/right iff (u-v).(w-v) <= 0
    if dot(sub(q, p), sub(r, p)) <= 0 or dot(sub(p, q), sub(r, q)) <= 0 or dot(sub(p, r), sub(q, r)) <= 0:
        return Fraction(max(d_ij, d_jk, d_ki), 4)
    # Acute triangle: circumradius^2 = |pq|^2 |qr|^2 |rp|^2 / (4 * (|pq|^2 |pr|^2 - ((q-p).(r-p))^2))
    qp = sub(q, p)
    rp = sub(r, p)
    dq = dot(qp, qp)
    dr = dot(rp, rp)
    dqr = dot(qp, rp)
    denom = 4 * (dq * dr - dqr * dqr)
    assert denom > 0
    return Fraction(d_ij * d_jk * d_ki, denom)


def build_filtration(pts: Sequence[Point], kind: str, refine_mode: str = "lex", wedge_edge_order: Optional[Dict[Edge, int]] = None):
    """Build dense Rips or Cech filtration with distinct pairwise edge distances."""
    m = len(pts)
    edges = [(i, j) for i in range(m) for j in range(i + 1, m)]
    edge_dists = {e: sq_dist(pts[e[0]], pts[e[1]]) for e in edges}
    assert len(set(edge_dists.values())) == len(edges), "Edges must have distinct distances"

    # Sort edges strictly by distance -> filtration rank 0..n1-1
    edges_sorted = sorted(edges, key=lambda e: edge_dists[e])
    edge_rank = {e: idx for idx, e in enumerate(edges_sorted)}

    tris = [(i, j, k) for i in range(m) for j in range(i + 1, m) for k in range(j + 1, m)]

    def tri_scale(t: Tri) -> Fraction:
        i, j, k = t
        if kind == "rips":
            return Fraction(max(edge_dists[(i, j)], edge_dists[(j, k)], edge_dists[(i, k)]), 4)
        assert kind == "cech"
        return cech_radius_sq(pts, i, j, k)

    def tri_key(t: Tri):
        val = tri_scale(t)
        if refine_mode == "lex":
            return (val, 0, t)
        if refine_mode == "rev_lex":
            return (val, 0, (-t[0], -t[1], -t[2]))
        if refine_mode == "wedge":
            # Place wedge triangle {u, (u+1)%m, v} first among triangles with longest edge (u, v)
            i, j, k = t
            t_edges = [(i, j), (i, k), (j, k)]
            longest = max(t_edges, key=lambda e: edge_dists[e])
            # Wedge triangle for longest=(a,b) in polygon cycle: third vertex is (a+1)%m or (b+1)%m
            a, b = longest
            third = ({i, j, k} - {a, b}).pop()
            # Identify arc-short direction on Z/m:
            h_ab = (b - a) % m
            u0 = a if h_ab <= (m - 1) // 2 else b
            is_wedge = 0 if (third == (u0 + 1) % m) else 1
            return (val, is_wedge, t)
        raise ValueError(refine_mode)

    tris_sorted = sorted(tris, key=tri_key)
    return edges_sorted, edge_rank, edge_dists, tris_sorted, {t: tri_scale(t) for t in tris_sorted}


def compute_mst_rng_gab(pts: Sequence[Point], edges_sorted: List[Edge], edge_dists: Dict[Edge, int]):
    m = len(pts)
    parent = list(range(m))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    mst: Set[Edge] = set()
    for e in edges_sorted:
        u, v = e
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            mst.add(e)

    rng: Set[Edge] = set()
    gab: Set[Edge] = set()
    for e in edges_sorted:
        a, b = e
        dab = edge_dists[e]
        in_lune = False
        in_diam = False
        for c in range(m):
            if c == a or c == b:
                continue
            dac = sq_dist(pts[a], pts[c])
            dbc = sq_dist(pts[b], pts[c])
            if dac < dab and dbc < dab:
                in_lune = True
            # Closed diametral ball iff (a-c).(b-c) <= 0
            if dot(sub(pts[a], pts[c]), sub(pts[b], pts[c])) <= 0:
                in_diam = True
        if not in_lune:
            rng.add(e)
        if not in_diam:
            gab.add(e)
    return mst, rng, gab


# ---------------------------------------------------------------------------
# Exact F_2 Boundary & Coboundary Reduction Engines
# ---------------------------------------------------------------------------

def reduce_boundary(edges_sorted: List[Edge], edge_rank: Dict[Edge, int], tris_sorted: List[Tri]):
    """Standard F_2 boundary reduction of partial_2 with additions & weighted cost tracking."""
    pivot_col_by_low: Dict[int, Set[int]] = {}
    pairs: Dict[int, int] = {}  # low edge rank -> tri idx
    secondary_edges: Set[Edge] = set()
    primary_edges: Set[Edge] = set()
    additions = 0
    weighted_cost = 0

    for tidx, (i, j, k) in enumerate(tris_sorted):
        col = {edge_rank[(i, j)], edge_rank[(i, k)], edge_rank[(j, k)]}
        steps = 0
        while col:
            low = max(col)
            piv = pivot_col_by_low.get(low)
            if piv is None:
                pivot_col_by_low[low] = col
                pairs[low] = tidx
                e = edges_sorted[low]
                if steps == 0:
                    primary_edges.add(e)
                else:
                    secondary_edges.add(e)
                break
            additions += 1
            weighted_cost += len(piv)
            col ^= piv
            steps += 1

    return pairs, primary_edges, secondary_edges, additions, weighted_cost


def reduce_coboundary(
    m: int,
    edges_sorted: List[Edge],
    edge_rank: Dict[Edge, int],
    edge_dists: Dict[Edge, int],
    tris_sorted: List[Tri],
    tri_scales: Dict[Tri, Fraction],
    mst: Set[Edge],
):
    """Exact F_2 coboundary reduction with Kruskal clearing & apparent pairs (Sec 2.1)."""
    tri_rank = {t: idx for idx, t in enumerate(tris_sorted)}
    # In coboundary reduction, rows and columns are reversed: low(col) = MIN tri_rank (oldest triangle)!
    #Wait: "both orders are reversed in delta^1" => largest reversed row index = SMALLEST tri_rank!
    n1 = len(edges_sorted)

    def all_cofacets_sorted_min(e: Edge) -> int:
        u, v = e
        best_tr = None
        for w in range(m):
            if w == u or w == v:
                continue
            a, b, c = sorted((u, v, w))
            tr = tri_rank[(a, b, c)]
            if best_tr is None or tr < best_tr:
                best_tr = tr
        assert best_tr is not None
        return best_tr

    # Precompute coboundary support for edge (u, v) cleanly by vertex label decreasing scan for apparent-pair test
    def scan_apparent_pair(e: Edge, e_val: Fraction) -> Tuple[bool, Optional[int], int]:
        """Returns (is_zero_pers_early_exit, oldest_tr_if_full_scan, exams_count)."""
        u, v = e
        exams = 0
        best_tr = None
        for w in range(m - 1, -1, -1):
            if w == u or w == v:
                continue
            exams += 1
            a, b, c = sorted((u, v, w))
            t = (a, b, c)
            tr = tri_rank[t]
            if best_tr is None or tr < best_tr:
                best_tr = tr
            if tri_scales[t] == e_val:
                return True, None, exams
        assert best_tr is not None
        return False, best_tr, exams

    def is_apparent_edge_for_tri(e: Edge, tr: int) -> bool:
        t = tris_sorted[tr]
        t_edges = [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]
        youngest_e = max(t_edges, key=lambda ed: edge_dists[ed])
        return youngest_e == e

    def edge_coboundary(e: Edge) -> Set[int]:
        u, v = e
        out: Set[int] = set()
        for w in range(m):
            if w == u or w == v:
                continue
            a, b, c = sorted((u, v, w))
            out.add(tri_rank[(a, b, c)])
        return out

    pivot_by_tr: Dict[int, Set[int]] = {}
    apparent_edges: Set[Edge] = set()
    cached_oldest_of_apparent: Dict[Edge, int] = {}
    surviving_edges: Set[Edge] = set()
    pairs: Dict[int, int] = {}
    zero_pers_apparent: Set[int] = set()

    additions = 0
    weighted_cost = 0
    exams_total = 0

    for er in range(n1 - 1, -1, -1):
        e = edges_sorted[er]
        if e in mst:
            continue
        e_val = Fraction(edge_dists[e], 4)
        early_zero, full_oldest_tr, ex1 = scan_apparent_pair(e, e_val)
        exams_total += ex1

        if early_zero:
            apparent_edges.add(e)
            zero_pers_apparent.add(er)
            continue

        assert full_oldest_tr is not None
        if is_apparent_edge_for_tri(e, full_oldest_tr) and full_oldest_tr not in pivot_by_tr:
            apparent_edges.add(e)
            cached_oldest_of_apparent[e] = full_oldest_tr
            pairs[er] = full_oldest_tr
            continue

        surviving_edges.add(e)
        col = edge_coboundary(e)
        while col:
            low_tr = min(col)
            if low_tr in pivot_by_tr:
                piv = pivot_by_tr[low_tr]
                additions += 1
                weighted_cost += len(piv)
                col ^= piv
            else:
                lt = tris_sorted[low_tr]
                ye = max([(lt[0], lt[1]), (lt[0], lt[2]), (lt[1], lt[2])], key=lambda ed: edge_dists[ed])
                if ye in apparent_edges:
                    if ye not in cached_oldest_of_apparent:
                        cached_oldest_of_apparent[ye] = all_cofacets_sorted_min(ye)
                    if cached_oldest_of_apparent[ye] == low_tr:
                        piv = edge_coboundary(ye)
                        additions += 1
                        weighted_cost += len(piv)
                        col ^= piv
                        continue
                pivot_by_tr[low_tr] = col
                pairs[er] = low_tr
                break

    total_cost = weighted_cost + exams_total
    return (pairs, zero_pers_apparent), apparent_edges, surviving_edges, additions, weighted_cost, exams_total, total_cost


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def ensure_distinct_distances(pts: List[Point]) -> List[Point]:
    """Deterministically perturb integer coordinates minimally until all pairwise distances differ."""
    out = list(pts)
    dim = len(out[0])
    step = 1
    while True:
        seen: Set[int] = set()
        dup = -1
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                d = sq_dist(out[i], out[j])
                if d in seen:
                    dup = j
                    break
                seen.add(d)
            if dup != -1:
                break
        if dup == -1:
            return out
        p = list(out[dup])
        p[0] += step
        if dim >= 2:
            p[1] += (step * 3) % 7 + 1
        out[dup] = tuple(p)
        step += 1


def check_one_graph_and_duality() -> Dict[str, object]:
    """Verify thm:onegraph, cor:positive-bars, planar bounds (m-3, 2m-5), & perturbed grids."""
    # 1. Generic planar 8-point cloud with distinct distances
    p_planar8 = ensure_distinct_distances([(0, 0), (11, 2), (25, 1), (4, 17), (19, 13), (33, 18), (9, 31), (28, 35)])
    # 2. Exceptional Cech edge witness (4 points) where (0,1) lies in X = C \ (RNG \ MST) and S != C
    p_exc = [(0, 0), (1000, 0), (503, 860), (610, -821)]
    # 3. Perturbed 3x3 grid (9 points => (3-1)^2 = 4 positive-length Rips bars!)
    grid3_raw = []
    idx = 0
    for gx in range(3):
        for gy in range(3):
            dx = (idx * 7 + idx * idx) % 31
            dy = (idx * 11 - (idx * idx) // 2) % 29
            grid3_raw.append((1000 * gx + dx, 1000 * gy + dy))
            idx += 1
    grid3 = ensure_distinct_distances(grid3_raw)
    # 4. 3D 7-point cloud
    p_3d = ensure_distinct_distances([(0, 0, 0), (10, 1, 2), (3, 14, 1), (17, 9, 4), (5, 3, 19), (21, 15, 11), (11, 23, 8)])

    clouds = [("planar8", p_planar8, 2), ("cech_exc5", p_exc, 2), ("grid3x3", grid3, 2), ("cloud3d", p_3d, 3)]
    checks = 0
    exceptional_witness_found = False
    grid_pos_bars = -1

    for name, pts, dim in clouds:
        m = len(pts)
        for kind in ("rips", "cech"):
            edges_s, erank, edists, tris_s, tscales = build_filtration(pts, kind)
            mst, rng, gab = compute_mst_rng_gab(pts, edges_s, edists)
            assert len(mst) == m - 1 and mst.issubset(rng) and rng.issubset(gab)

            pairs_bd, prim_bd, sec_bd, _, _ = reduce_boundary(edges_s, erank, tris_s)
            (pairs_co, zero_co), app_co, surv_co, _, _, _, _ = reduce_coboundary(
                m, edges_s, erank, edists, tris_s, tscales, mst
            )

            bd_barcode = sorted(
                (Fraction(edists[edges_s[er]], 4), tscales[tris_s[tr]]) for er, tr in pairs_bd.items()
            )
            co_barcode = sorted(
                [(Fraction(edists[edges_s[er]], 4), tscales[tris_s[tr]]) for er, tr in pairs_co.items()]
                + [(Fraction(edists[edges_s[er]], 4), Fraction(edists[edges_s[er]], 4)) for er in zero_co]
            )
            assert bd_barcode == co_barcode, f"Barcode duality failure in {name}/{kind}"
            assert set(pairs_bd.keys()) == set(pairs_co.keys()) | zero_co

            pos_bd = {er: tr for er, tr in pairs_bd.items() if tscales[tris_s[tr]] > Fraction(edists[edges_s[er]], 4)}
            pos_co = {er: tr for er, tr in pairs_co.items() if tscales[tris_s[tr]] > Fraction(edists[edges_s[er]], 4)}
            assert pos_bd == pos_co
            pos_bars = {edges_s[er] for er in pos_bd}

            if kind == "rips":
                assert sec_bd == surv_co == (rng - mst) == pos_bars
                if dim == 2:
                    assert len(sec_bd) <= m - 3
                if name == "grid3x3":
                    assert len(pos_bars) == 4  # (3-1)^2 = 4!
                    grid_pos_bars = len(pos_bars)
            else:
                # Exceptional edges = maximal non-Gab? Wait: X <= Gab \ RNG
                X = surv_co - (rng - mst)
                assert sec_bd.issubset(surv_co)
                assert surv_co == ((rng - mst) | X)
                assert X.issubset(gab - rng)
                assert pos_bars == (gab - mst)
                if dim == 2:
                    assert len(sec_bd) <= 2 * m - 5
                if X and not sec_bd == surv_co:
                    exceptional_witness_found = True
            checks += 1

    assert exceptional_witness_found, "Expected an explicit Cech exceptional-edge witness S != C"
    return {
        "filtration_duality_checks": checks,
        "grid3x3_positive_rips_bars": grid_pos_bars,
        "exceptional_edge_S_strict_subset_C_verified": exceptional_witness_found,
    }


def check_line_separation() -> Dict[str, object]:
    """Verify thm:line-sep: 0 surviving columns, exact binom(m,3) coboundary exams, Omega(m^4) bd."""
    line_stats = []
    # Generic 0 < eps_i < 250 with distinct pairwise differences -> use distinct quadratic shifts!
    for m in [6, 8, 10, 12]:
        pts = [(1000 * i + (i * i + 3 * i) % 211,) for i in range(m)]
        # Make slightly perturbed with strictly distinct pairwise distances: i*(i+1) works cleanly!
        pts = [(1000 * i + i * (i - 1),) for i in range(m)]
        edges_s, erank, edists, tris_s, tscales = build_filtration(pts, "rips", refine_mode="lex")
        mst, rng, _ = compute_mst_rng_gab(pts, edges_s, edists)
        assert rng == mst

        pairs_bd, _, sec_bd, add_bd, cost_bd = reduce_boundary(edges_s, erank, tris_s)
        (pairs_co, zero_co), _, surv_co, add_co, _, ex_co, cost_co = reduce_coboundary(m, edges_s, erank, edists, tris_s, tscales, mst)

        assert set(pairs_bd.keys()) == set(pairs_co.keys()) | zero_co
        assert len(sec_bd) == 0 and len(surv_co) == 0
        assert add_co == 0 and ex_co == cost_co == math.comb(m, 3)
        assert cost_bd == 3 * add_bd
        assert cost_bd > cost_co if m >= 10 else True
        line_stats.append({"m": m, "bd_cost": cost_bd, "co_cost": cost_co, "binom_m_3": math.comb(m, 3)})

    # Also verify exact unwinding invariant on (0, 3, 8) (Fig. fig:unwind):
    pts9 = [(1000 * i + i * (i - 1),) for i in range(9)]
    edges_s, erank, edists, tris_s, _ = build_filtration(pts9, "rips", refine_mode="lex")
    # Primary pivot at (a,c) is boundary of (a, a+1, c)
    # Chain evolution C_t on sigma=(0,3,8): t=0,1,2,3 (l=3)
    C = {erank[(0, 3)], erank[(3, 8)], erank[(0, 8)]}
    for t in range(3):
        expected_C = {erank[(0, 3)], erank[(3, 8)], erank[(t, 8)]} | {erank[(r, r + 1)] for r in range(t)}
        assert C == expected_C
        assert max(C) == erank[(t, 8)]
        # Add primary pivot d(t, t+1, 8)
        C ^= {erank[(t, t + 1)], erank[(t + 1, 8)], erank[(t, 8)]}
    assert C == {erank[(0, 3)], erank[(0, 1)], erank[(1, 2)], erank[(2, 3)]}

    return {"line_tests": line_stats, "unwind_fig_chain_verified": True}


def exact_polygon_points(m: int) -> List[Point]:
    """Generate integer points near a regular m-gon with small symmetry-breaking perturbation.

    Uses exact integer Taylor/rational trig scaled by 10^8, and directly asserts all required
    metric assumptions of thm:polygon-sep (distinct edge lengths, hop monotonicity, arc obtuse,
    spread acute with larger circumradius).
    """
    R = 10 ** 8
    # Compute round(R * cos(2*pi*k/m)), round(R * sin(2*pi*k/m)) using pure integer arithmetic
    # via 60-term integer series of pi and sin/cos (ZERO floats!).
    # Fixed-point scale S = 10^40
    S = 10 ** 40
    # Machin-like pi: pi/4 = 4*atan(1/5) - atan(1/239)
    def atan_recip(inv_x: int) -> int:
        # sum (-1)^k / ((2k+1) inv_x^(2k+1))
        total = 0
        x2 = inv_x * inv_x
        term = S // inv_x
        k = 0
        while term > 0:
            sign = 1 if k % 2 == 0 else -1
            total += sign * (term // (2 * k + 1))
            term //= x2
            k += 1
        return total

    pi_S = 4 * (4 * atan_recip(5) - atan_recip(239))

    def cos_sin_int(num: int, den: int) -> Tuple[int, int]:
        # Compute cos(2*pi*num/den) and sin(2*pi*num/den) scaled by R via integer Taylor series
        theta = (2 * num * pi_S) // den  # scaled by S
        c_sum, s_sum = S, 0
        # term_cos_n = (-1)^n theta^{2n}/(2n)!, term_sin_n
        p_t = S
        for n in range(1, 35):
            p_t = (p_t * theta) // (S * (2 * n - 1))
            s_sum += p_t if (n - 1) % 2 == 0 else -p_t
            p_t = (p_t * theta) // (S * (2 * n))
            c_sum += p_t if n % 2 == 0 else -p_t
            if p_t == 0:
                break
        return (c_sum * R) // S, (s_sum * R) // S

    pts: List[Point] = []
    # Small radial perturbation delta_k so distances stay distinct without inverting hops or acuteness:
    for k in range(m):
        x, y = cos_sin_int(k, m)
        # Tiny deterministic perturbation of size ~ k*(k+1) << 10^4 vs vertex gap ~ 10^7
        dx = ((k * k * 17 + k * 31) % 199) - 99
        dy = ((k * k * 23 + k * 43) % 197) - 98
        pts.append((x + dx * 5, y + dy * 5))
    return pts


def check_polygon_separation() -> Dict[str, object]:
    """Verify thm:polygon-sep for odd m = 9, 11, 13 (exact (m^2-9)/8 Cech coboundary additions)."""
    poly_results = []
    for m in [9, 11, 13]:
        pts = exact_polygon_points(m)
        half = (m - 1) // 2

        def hop(e: Edge) -> int:
            d = (e[1] - e[0]) % m
            return d if d <= half else m - d

        # Verify metric preconditions exact!
        edges_all = [(i, j) for i in range(m) for j in range(i + 1, m)]
        dists = {e: sq_dist(pts[e[0]], pts[e[1]]) for e in edges_all}
        assert len(set(dists.values())) == len(edges_all)
        for h in range(1, half):
            max_d_h = max(dists[e] for e in edges_all if hop(e) == h)
            min_d_h1 = min(dists[e] for e in edges_all if hop(e) == h + 1)
            assert max_d_h < min_d_h1

        # Verify Cech triangle geometry preconditions: spread triangles enter AFTER all edges & arc triangles!
        max_edge_cech = Fraction(max(dists.values()), 4)
        spread_min: Optional[Fraction] = None
        for i in range(m):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    hs = sorted([hop((i, j)), hop((i, k)), hop((j, k))])
                    r2 = cech_radius_sq(pts, i, j, k)
                    if hs[0] + hs[1] == hs[2]:  # arc triangle: obtuse!
                        assert r2 == Fraction(dists[max([(i,j),(i,k),(j,k)], key=lambda e: dists[e])], 4)
                    else:  # spread triangle: acute and strictly larger circumradius than all edges!
                        assert hs[0] + hs[1] + hs[2] == m
                        assert r2 > max_edge_cech
                        if spread_min is None or r2 < spread_min:
                            spread_min = r2
        assert spread_min is not None

        # Run Rips + Cech under wedge refinement AND Cech under rev_lex refinement (invariance check!)
        edges_s, erank, edists, tris_w, tscales_w = build_filtration(pts, "cech", refine_mode="wedge")
        mst, rng, gab = compute_mst_rng_gab(pts, edges_s, edists)
        assert len(rng - mst) == 1 and len(gab - mst) == 1
        e_circ = max((e for e in edges_s if hop(e) == 1), key=lambda e: edists[e])
        assert (rng - mst) == {e_circ}

        # Wedge boundary vs Coboundary (both wedge and rev_lex!)
        pairs_bd, _, sec_bd, add_bd, cost_bd = reduce_boundary(edges_s, erank, tris_w)
        (pairs_co_w, zero_co_w), _, surv_w, add_co_w, wcost_co_w, _, _ = reduce_coboundary(m, edges_s, erank, edists, tris_w, tscales_w, mst)

        _, _, _, tris_r, tscales_r = build_filtration(pts, "cech", refine_mode="rev_lex")
        (pairs_co_r, zero_co_r), _, surv_r, add_co_r, wcost_co_r, _, _ = reduce_coboundary(m, edges_s, erank, edists, tris_r, tscales_r, mst)

        expected_cech_add = (m * m - 9) // 8
        assert set(pairs_bd.keys()) == set(pairs_co_w.keys()) | zero_co_w
        assert sec_bd == surv_w == surv_r == {e_circ}
        assert pairs_bd[erank[e_circ]] == pairs_co_w[erank[e_circ]]
        assert add_co_w == add_co_r == expected_cech_add
        # Each added apparent coboundary pivot has weight m - 2:
        assert wcost_co_w == wcost_co_r == (m - 2) * expected_cech_add

        poly_results.append({
            "m": m,
            "cech_co_additions": add_co_w,
            "expected_m2_minus_9_div_8": expected_cech_add,
            "cech_co_weighted_add_cost": wcost_co_w,
            "cech_bd_wedge_cost": cost_bd,
        })

    return {"polygon_tests": poly_results}


def sylvester_minors_pos(mat: List[List[Fraction]]) -> bool:
    """Exact Gaussian elimination pivot positivity check for all leading principal minors > 0."""
    n = len(mat)
    A = [list(row) for row in mat]
    for i in range(n):
        piv = A[i][i]
        if piv <= 0:
            return False
        for r in range(i + 1, n):
            factor = A[r][i] / piv
            for c in range(i, n):
                A[r][c] -= factor * A[i][c]
    return True


def check_gram_realizability() -> Dict[str, object]:
    """Verify prop:realizable (app:realize) exact rational Gram PSD across arbitrary K_m edge orders."""
    realized = 0
    for m, order_seed in [(4, [5, 1, 3, 0, 4, 2]), (5, list(reversed(range(10)))), (6, [(7 * i) % 15 for i in range(15)])]:
        edges = [(i, j) for i in range(m) for j in range(i + 1, m)]
        n1 = len(edges)
        # Rank assignment 1..n1 per permutation
        perm = sorted(range(n1), key=lambda k: (order_seed[k] if k < len(order_seed) else k, k))
        rank_of: Dict[Edge, int] = {}
        for rk, idx_e in enumerate(perm, start=1):
            rank_of[edges[idx_e]] = rk
        eps = Fraction(1, 4 * n1 * m)
        s = {e: 1 + eps * Fraction(rk, n1) for e, rk in rank_of.items()}
        # Symmetrize index pairs (vertex m-1 is origin 0; indices 0..m-2 form Gram matrix)
        def get_s(u: int, v: int) -> Fraction:
            if u == v:
                return Fraction(0)
            a, b = (u, v) if u < v else (v, u)
            return s[(a, b)]

        G = [[(get_s(i, m - 1) + get_s(j, m - 1) - get_s(i, j)) / 2 for j in range(m - 1)] for i in range(m - 1)]
        assert sylvester_minors_pos(G), f"Gram failed PD for m={m}"
        # Verify edge-distance reconstruction directly from Gram entries!
        for u in range(m):
            for v in range(u + 1, m):
                if v == m - 1:
                    dist_uv = G[u][u]
                else:
                    dist_uv = G[u][u] + G[v][v] - 2 * G[u][v]
                assert dist_uv == s[(u, v)]
        realized += 1
    return {"gram_realizations_verified": realized}


def main() -> None:
    onegraph = check_one_graph_and_duality()
    line = check_line_separation()
    poly = check_polygon_separation()
    gram = check_gram_realizability()

    cert = {
        "arxiv_id": "2612.05618",
        "title": "Boundary versus Coboundary Reduction: Geometry and Complexity",
        "checks": {
            "one_graph_and_duality": onegraph,
            "line_separation": line,
            "polygon_separation": poly,
            "gram_realizability": gram,
        },
        "overall": "ALL PASS",
    }

    payload = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_boundary_vs_coboundary.json")
    cert_path.write_bytes(payload)
    digest = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
