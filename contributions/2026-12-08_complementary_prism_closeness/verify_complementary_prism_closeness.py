#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.06989 (Complementary Prism Closeness)."""

from __future__ import annotations

import hashlib
import json
from collections import deque
from fractions import Fraction


def bfs_distances(n: int, edges: list[tuple[int, int]]) -> dict[tuple[int, int], int]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    dist: dict[tuple[int, int], int] = {}
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] == -1:
                    d[v] = d[u] + 1
                    q.append(v)
        for t in range(n):
            dist[(s, t)] = d[t]
    return dist


def closeness(n: int, edges: list[tuple[int, int]]) -> Fraction:
    dist = bfs_distances(n, edges)
    total = Fraction(0, 1)
    for i in range(n):
        for j in range(n):
            if i != j and dist[(i, j)] > 0:
                total += Fraction(1, 1 << dist[(i, j)])
    return total


def residual_closeness(n: int, edges: list[tuple[int, int]]) -> Fraction:
    vals = []
    for idx in range(len(edges)):
        sub = edges[:idx] + edges[idx + 1 :]
        vals.append(closeness(n, sub))
    return min(vals)


def additional_closeness(n: int, edges: list[tuple[int, int]]) -> Fraction:
    edge_set = {(min(u, v), max(u, v)) for u, v in edges}
    vals = []
    for u in range(n):
        for v in range(u + 1, n):
            if (u, v) not in edge_set:
                vals.append(closeness(n, edges + [(u, v)]))
    return max(vals)


def complementary_prism_edges(n: int, base_edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    base_set = {(min(u, v), max(u, v)) for u, v in base_edges}
    comp_edges = [
        (n + u, n + v)
        for u in range(n)
        for v in range(u + 1, n)
        if (u, v) not in base_set
    ]
    bridge_edges = [(i, n + i) for i in range(n)]
    return list(base_set) + comp_edges + bridge_edges


def cartesian_k2_edges(n: int, base_edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    e2 = [(n + u, n + v) for u, v in base_edges]
    br = [(i, n + i) for i in range(n)]
    return base_edges + e2 + br


def complete_edges(n: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def star_edges(n: int) -> list[tuple[int, int]]:
    return [(0, i) for i in range(1, n)]


def path_edges(n: int) -> list[tuple[int, int]]:
    return [(i, i + 1) for i in range(n - 1)]


def cycle_edges(n: int) -> list[tuple[int, int]]:
    return [(i, (i + 1) % n) for i in range(n)]


def distance2_count(n: int, edges: list[tuple[int, int]]) -> int:
    dist = bfs_distances(n, edges)
    return sum(1 for i in range(n) for j in range(n) if dist[(i, j)] == 2)


def main() -> int:
    checks: list[dict[str, str]] = []

    # 1. Theorem 1: C(G box K2) = 3*C(G) + n
    for name, n, e in [
        ("K4", 4, complete_edges(4)),
        ("P5", 5, path_edges(5)),
        ("S5", 5, star_edges(5)),
        ("C6", 6, cycle_edges(6)),
    ]:
        cg = closeness(n, e)
        cgk2 = closeness(2 * n, cartesian_k2_edges(n, e))
        assert cgk2 == 3 * cg + n, (name, cgk2, 3 * cg + n)
        checks.append({"check": f"thm1_{name}", "value": str(cgk2)})

    # 2. Theorem 2: C(G G_bar) = (N2(G) + N2(G_bar) + 9n^2 - n) / 8
    for n in range(3, 8):
        for tag, e in [("P", path_edges(n)), ("S", star_edges(n)), ("C", cycle_edges(n)), ("K", complete_edges(n))]:
            e_set = {(min(u, v), max(u, v)) for u, v in e}
            e_comp = [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in e_set]
            n2_g = distance2_count(n, e)
            n2_c = distance2_count(n, e_comp)
            exact = closeness(2 * n, complementary_prism_edges(n, e))
            formula = Fraction(n2_g + n2_c + 9 * n * n - n, 8)
            assert exact == formula, (tag, n, exact, formula)
            checks.append({"check": f"thm2_{tag}{n}", "value": str(exact)})

    # 3. Complete graph Kn (Theorems 3-5, n >= 3; n = 2 is P_2 so edge (0,1) is a bridge)
    for n in range(3, 6):
        pe = complementary_prism_edges(n, complete_edges(n))
        assert closeness(2 * n, pe) == Fraction(9 * n * n - n, 8)
        assert residual_closeness(2 * n, pe) == Fraction(9 * n * n - 7 * n - 2, 8)
        assert additional_closeness(2 * n, pe) == Fraction(9 * n * n - n + 6, 8)
    checks.append({"check": "complete_K3_to_K5", "value": "exact"})

    # 4. Star graph Sn (Theorems 6-8)
    for n in range(3, 7):
        pe = complementary_prism_edges(n, star_edges(n))
        assert closeness(2 * n, pe) == Fraction(5 * n * n - 2 * n + 1, 4)
        assert residual_closeness(2 * n, pe) == Fraction(5 * n * n - 5 * n, 4)
        assert additional_closeness(2 * n, pe) == Fraction(5 * n * n - n + 2, 4)
    checks.append({"check": "star_S3_to_S6", "value": "exact"})

    # 5. Path graph Pn (Theorems 9-11)
    for n in range(3, 9):
        pe = complementary_prism_edges(n, path_edges(n))
        c = closeness(2 * n, pe)
        r = residual_closeness(2 * n, pe)
        a = additional_closeness(2 * n, pe)
        if n == 3:
            assert (c, r, a) == (Fraction(10, 1), Fraction(15, 2), Fraction(11, 1))
        elif n == 4:
            assert (c, r, a) == (Fraction(37, 2), Fraction(133, 8), Fraction(77, 4))
        elif n == 5:
            assert (c, r, a) == (Fraction(117, 4), Fraction(218, 8), Fraction(61, 2))
        elif n == 6:
            assert (c, r, a) == (Fraction(336, 8), Fraction(317, 8), Fraction(87, 2))
        else:
            assert (c, r, a) == (
                Fraction(9 * n * n + 3 * n - 6, 8),
                Fraction(9 * n * n - 7, 8),
                Fraction(9 * n * n + 3 * n + 8, 8),
            )
    checks.append({"check": "path_P3_to_P8", "value": "exact"})

    # 6. Cycle graph Cn (Theorems 12-14)
    for n in range(4, 10):
        pe = complementary_prism_edges(n, cycle_edges(n))
        c = closeness(2 * n, pe)
        r = residual_closeness(2 * n, pe)
        a = additional_closeness(2 * n, pe)
        if n == 4:
            assert (c, r, a) == (Fraction(18, 1), Fraction(129, 8), Fraction(77, 4))
        elif n == 5:
            assert (c, r, a) == (Fraction(30, 1), Fraction(225, 8), Fraction(61, 2))
        elif n == 6:
            assert (c, r, a) == (Fraction(171, 4), Fraction(325, 8), Fraction(175, 4))
        elif n == 7:
            assert (c, r, a) == (Fraction(231, 4), Fraction(443, 8), Fraction(59, 1))
        else:
            assert (c, r, a) == (
                Fraction(9 * n * n + 3 * n, 8),
                Fraction(9 * n * n + 2, 8),
                Fraction(9 * n * n + 3 * n + 14, 8),
            )
    checks.append({"check": "cycle_C4_to_C9", "value": "exact"})

    digest = hashlib.sha256(
        json.dumps(checks, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
