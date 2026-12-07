"""Zero-float exact rational (Fraction + integer min-cost flow) verifier for arXiv:2612.06772:
Lin-Lu-Yau Curvature by Counting: Closed Formulas at Pairs of Vertices
(Victor Mijailovic, Mircea Petrache).
"""

import hashlib
import itertools
import json
from collections import deque
from fractions import Fraction


def all_pairs_dist(n: int, adj: list[list[int]]) -> list[list[int]]:
    dist = [[-1] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[s][w] == -1:
                    dist[s][w] = dist[s][u] + 1
                    q.append(w)
    return dist


def exact_w1_transport(
    n: int, dist: list[list[int]], adj: list[list[int]], x: int, y: int, alpha: Fraction
) -> Fraction:
    """Exact W_1(m_x^alpha, m_y^alpha) in pure Fraction using integer min-cost max-flow."""
    dx = len(adj[x])
    dy = len(adj[y])
    a_num, a_den = alpha.numerator, alpha.denominator
    scale = a_den * dx * dy
    # Supply mu_x: alpha on x, (1 - alpha)/dx on nbrs of x
    sup = [0] * n
    sup[x] += a_num * dx * dy
    mass_nbr_x = (a_den - a_num) * dy
    for u in adj[x]:
        sup[u] += mass_nbr_x
    # Demand mu_y: alpha on y, (1 - alpha)/dy on nbrs of y
    dem = [0] * n
    dem[y] += a_num * dx * dy
    mass_nbr_y = (a_den - a_num) * dx
    for v in adj[y]:
        dem[v] += mass_nbr_y
    assert sum(sup) == scale and sum(dem) == scale

    # Support nodes U = {x} u N(x), V = {y} u N(y): net_sup[u] = sup[u] - dem[u]
    # Bipartite min-cost flow on all nodes U -> V directly with edge cost = dist[u][v]:
    u_nodes = sorted({x} | set(adj[x]))
    v_nodes = sorted({y} | set(adj[y]))
    src = 0
    nu = len(u_nodes)
    nv = len(v_nodes)
    snk = 1 + nu + nv
    total_nodes = snk + 1

    graph = [[] for _ in range(total_nodes)]

    def add_edge(fr: int, to: int, cap: int, cost: int) -> None:
        graph[fr].append([to, cap, cost, len(graph[to])])
        graph[to].append([fr, 0, -cost, len(graph[fr]) - 1])

    for i, u in enumerate(u_nodes):
        add_edge(src, 1 + i, sup[u], 0)
    for j, v in enumerate(v_nodes):
        add_edge(1 + nu + j, snk, dem[v], 0)
    for i, u in enumerate(u_nodes):
        for j, v in enumerate(v_nodes):
            add_edge(1 + i, 1 + nu + j, scale, dist[u][v])

    # Successive shortest augmenting path (SPFA) on exact integers
    inf = 10 ** 18
    total_cost = 0
    total_flow = 0
    while total_flow < scale:
        d = [inf] * total_nodes
        par_n = [-1] * total_nodes
        par_e = [-1] * total_nodes
        in_q = [False] * total_nodes
        d[src] = 0
        q = deque([src])
        in_q[src] = True
        while q:
            cur = q.popleft()
            in_q[cur] = False
            for idx, (nxt, cap, cost, _) in enumerate(graph[cur]):
                if cap > 0 and d[cur] + cost < d[nxt]:
                    d[nxt] = d[cur] + cost
                    par_n[nxt] = cur
                    par_e[nxt] = idx
                    if not in_q[nxt]:
                        q.append(nxt)
                        in_q[nxt] = True
        assert par_n[snk] != -1
        push = scale - total_flow
        cur = snk
        while cur != src:
            p = par_n[cur]
            e = par_e[cur]
            push = min(push, graph[p][e][1])
            cur = p
        cur = snk
        while cur != src:
            p = par_n[cur]
            e = par_e[cur]
            rev = graph[p][e][3]
            graph[p][e][1] -= push
            graph[cur][rev][1] += push
            cur = p
        total_flow += push
        total_cost += push * d[snk]
    return Fraction(total_cost, scale)


def lly_curvature(
    n: int, dist: list[list[int]], adj: list[list[int]], x: int, y: int, alpha: Fraction
) -> Fraction:
    w1 = exact_w1_transport(n, dist, adj, x, y, alpha)
    k_alpha = Fraction(1) - w1 / dist[x][y]
    return k_alpha / (Fraction(1) - alpha)


def graph_from_edges(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return [sorted(s) for s in adj]


def main() -> int:
    passed = 0
    total = 0
    summary = []

    # Concrete finite graphs:
    # 1. C_6 (hexagonal 6-cycle): adj k_LLY = 0, opposite vertices d=3 have k_LLY = 2/3!
    c6 = graph_from_edges(6, [(i, (i + 1) % 6) for i in range(6)])
    # 2. Q_3 hypercube (8 vertices): adj k_LLY = 2/3
    q3 = graph_from_edges(8, [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if not ((u >> b) & 1)])
    # 3. Petersen graph (10 vertices, 3-regular, girth 5): adj k_LLY = -2/3? Wait: for triangle-free 3-regular? No, Petersen has girth 5 => 4-cycle free, exact formula check!
    pet_edges = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]
    pet = graph_from_edges(10, pet_edges)
    # 4. Complete K_5: all pairs distance 1 with 3 common neighbors => (2 + 3)/4 = 5/4!
    k5 = graph_from_edges(5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
    # 5. Finite ball of T_3 square C_4: take 3-edge star/path-ball K_{1,3} square C_4 (16 vertices):
    #    Wait: center 0 of K_{1,3} has degree 3, so vertex (0, 0) in K_{1,3} x C_4 has degree 3+2 = 5!
    #    Check pair x=(0, 0) and y=(0, 2) (opposite corners of C_4 above tree center 0): paper states k_LLY = 2/5!!
    t3_ball_edges = [(0, 1), (0, 2), (0, 3)]
    c4_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    prod_edges = []
    for u, v in t3_ball_edges:
        for c in range(4):
            prod_edges.append((u * 4 + c, v * 4 + c))
    for u in range(4):
        for c1, c2 in c4_edges:
            prod_edges.append((u * 4 + c1, u * 4 + c2))
    t3_c4 = graph_from_edges(16, prod_edges)

    alphas = [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)]
    graphs = [("C6", c6), ("Q3", q3), ("Petersen", pet), ("K5", k5)]

    for name, adj in graphs:
        n = len(adj)
        dist = all_pairs_dist(n, adj)
        adj_curvs = []
        all_curvs = []
        for x in range(n):
            for y in range(x + 1, n):
                vals = [lly_curvature(n, dist, adj, x, y, al) for al in alphas]
                total += 1
                # Theorem thm:constancy: identical for ALL alpha in [1/2, 1)!
                assert len(set(vals)) == 1, f"{name} pair ({x},{y}) alpha mismatch: {vals}"
                k_val = vals[0]
                d_xy = dist[x][y]
                # Pair distance bound: -2/d < kappa_LLY(x, y) <= 2/d? Wait: for d=1 on K_5, 5/4 <= 2/1! For d>=1, |k_val| <= 2/d!
                assert Fraction(-2, d_xy) <= k_val <= Fraction(2, d_xy)
                passed += 1
                all_curvs.append(k_val)
                if d_xy == 1:
                    adj_curvs.append(k_val)
        # Proposition prop:mono: inf_{x, y} kappa_LLY == inf_{x ~ y} kappa_LLY!
        total += 1
        assert min(all_curvs) == min(adj_curvs)
        passed += 1
        summary.append(
            {
                "name": name,
                "min_adj": str(min(adj_curvs)),
                "max_all": str(max(all_curvs)),
            }
        )

    # Verify T_3 square C_4 theorem claim: opposite vertices ((0,0), (0,2)) at distance 2 have kappa_LLY == 2/5!
    dist_tc = all_pairs_dist(16, t3_c4)
    total += 1
    assert dist_tc[0][2] == 2
    curv_tc = [lly_curvature(16, dist_tc, t3_c4, 0, 2, al) for al in alphas]
    assert all(c == Fraction(2, 5) for c in curv_tc), f"Expected 2/5, got {curv_tc}"
    passed += 1

    cert_payload = {
        "arxiv_id": "2612.06772",
        "t3_c4_opposite": str(curv_tc[0]),
        "summary": summary,
        "passed_checks": passed,
        "total_checks": total,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
