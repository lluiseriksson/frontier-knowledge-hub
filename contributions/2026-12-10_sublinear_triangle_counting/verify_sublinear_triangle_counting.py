"""Exact zero-float verifier for arXiv:2612.08636 (Sublinear Triangle Counting)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def count_triangles(n: int, edges: list[tuple[int, int]]) -> tuple[int, list[int], dict[tuple[int, int], int]]:
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    t_v = [0] * n
    t_e = {(min(u, v), max(u, v)): 0 for u, v in edges}
    tri_total = 0
    for a in range(n):
        for b in range(a + 1, n):
            if b not in adj[a]:
                continue
            for c in range(b + 1, n):
                if c in adj[a] and c in adj[b]:
                    tri_total += 1
                    for v in (a, b, c):
                        t_v[v] += 1
                    for u, w in ((a, b), (a, c), (b, c)):
                        key = (min(u, w), max(u, w))
                        t_e[key] += 1
    return tri_total, t_v, t_e


def main() -> None:
    checks_passed = 0

    # Check 1: Exact vertex and edge triangle incidence identity sum_v t_v == 3*t and sum_e t_e == 3*t (eq:vertex-triangle-incidences)
    # Test K_4 (4 triangles), W_5 wheel with hub 0 and 5-cycle (5 triangles):
    k4_edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    w5_edges = [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]
    for n, edges, expected_t in ((4, k4_edges, 4), (6, w5_edges, 5)):
        t_cnt, t_v, t_e = count_triangles(n, edges)
        assert t_cnt == expected_t
        assert sum(t_v) == 3 * t_cnt
        assert sum(t_e.values()) == 3 * t_cnt
    checks_passed += 1

    # Check 2: Sublinear wedge estimator expectation sum_{all directed wedges} X_i / 3 == t & threshold split |T_1|+|T_2| == t
    # On W_5 (n=6), enumerate all wedges (u - v - w) with u < w centered at v:
    adj_w5 = [set() for _ in range(6)]
    for u, v in w5_edges:
        adj_w5[u].add(v)
        adj_w5[v].add(u)
    total_wedges = 0
    closed_wedges = 0
    for v in range(6):
        nbrs = sorted(adj_w5[v])
        for i in range(len(nbrs)):
            for j in range(i + 1, len(nbrs)):
                u, w = nbrs[i], nbrs[j]
                total_wedges += 1
                if w in adj_w5[u]:
                    closed_wedges += 1
    assert closed_wedges == 3 * 5 == 15
    # Uniform wedge estimator E[total_wedges * X / 3] == t:
    est_expectation = Fraction(closed_wedges, total_wedges) * Fraction(total_wedges) / Fraction(3)
    assert est_expectation == Fraction(5)
    checks_passed += 1

    # Check 3: Light/heavy triangle partition |T_1| + |T_2| = t (low-degree vertices vs all-heavy vertices) on W_5 with degree threshold theta = 3:
    deg_w5 = [len(adj_w5[v]) for v in range(6)]
    theta = 3  # deg(0) = 5 > 3 (heavy), deg(1..5) = 3 <= 3 (light):
    # Every triangle in W_5 contains 0 and two boundary cycle vertices {1..5}, so every triangle has >= 1 light vertex (|T_1| = 5, |T_2| = 0)!
    t_light = 0
    t_heavy = 0
    for a in range(6):
        for b in range(a + 1, 6):
            if b not in adj_w5[a]:
                continue
            for c in range(b + 1, 6):
                if c in adj_w5[a] and c in adj_w5[b]:
                    if min(deg_w5[a], deg_w5[b], deg_w5[c]) <= theta:
                        t_light += 1
                    else:
                        t_heavy += 1
    assert t_light + t_heavy == 5
    assert t_light == 5 and t_heavy == 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08636",
        "checks": checks_passed,
        "w5_closed_wedges": closed_wedges,
        "w5_total_wedges": total_wedges,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
