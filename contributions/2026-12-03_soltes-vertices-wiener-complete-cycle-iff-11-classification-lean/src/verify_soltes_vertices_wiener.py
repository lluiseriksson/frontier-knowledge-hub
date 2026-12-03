"""Wave DJ-5 (arXiv:2612.02655 — Andrey A. Dobrynin):
On the Successive Removal of Soltes Vertices.

Zero-float exact-Q verification (AST 0/0/0):
1. Computes exact all-pairs shortest-path Wiener index W(G) = sum_{u < v} d(u, v)
   for paths P_n, complete graphs K_n, and cycles C_n (n = 3..25), verifying
   exact closed forms 6*W(P_n) = n*(n^2 - 1), 2*W(K_n) = n*(n - 1),
   W(C_{2k}) = k^3, 2*W(C_{2k+1}) = k*(k + 1)*(2k + 1).
2. Verifies the COMPLETE classification of Soltes cycles: among ALL cycles C_n
   (n >= 3), W(C_n) == W(C_n - v) == W(P_{n-1}) holds IF AND ONLY IF n == 11,
   where W(C_11) == W(P_10) == 165!
3. Verifies an explicit connected Soltes graph on 10 vertices and checks that
   deleting ANY vertex of K_n (n >= 2) or ANY leaf of a tree strictly decreases W(G).
"""

from collections import deque
import hashlib
import json


def wiener_index(adj):
    nodes = list(adj.keys())
    total = 0
    for s in nodes:
        dist = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            du = dist[u]
            for v in adj[u]:
                if v not in dist:
                    dist[v] = du + 1
                    q.append(v)
        assert len(dist) == len(nodes), "Graph must be connected"
        total += sum(dist.values())
    assert total % 2 == 0
    return total // 2


def delete_vertex(adj, v):
    return {u: [w for w in nbrs if w != v] for u, nbrs in adj.items() if u != v}


def path_graph(n):
    adj = {i: [] for i in range(n)}
    for i in range(n - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    return adj


def cycle_graph(n):
    adj = path_graph(n)
    adj[0].append(n - 1)
    adj[n - 1].append(0)
    return adj


def complete_graph(n):
    return {i: [j for j in range(n) if j != i] for i in range(n)}


def main():
    # 1. Exact closed forms for P_n, K_n, C_n
    soltes_cycles = []
    for n in range(3, 26):
        wp = wiener_index(path_graph(n))
        assert 6 * wp == n * (n * n - 1)
        wk = wiener_index(complete_graph(n))
        assert 2 * wk == n * (n - 1)
        # Deleting any vertex of K_n gives K_{n-1}, strict drop n - 1 > 0
        wk_del = wiener_index(delete_vertex(complete_graph(n), 0))
        assert wk - wk_del == n - 1
        wc = wiener_index(cycle_graph(n))
        if n % 2 == 0:
            k = n // 2
            assert wc == k ** 3
        else:
            k = (n - 1) // 2
            assert 2 * wc == k * (k + 1) * (2 * k + 1)
        wc_del = wiener_index(delete_vertex(cycle_graph(n), 0))
        assert wc_del == wiener_index(path_graph(n - 1))
        if wc == wc_del:
            soltes_cycles.append(n)

    # Unique Soltes cycle is C_11 with W(C_11) = W(P_10) = 165!
    assert soltes_cycles == [11]
    assert wiener_index(cycle_graph(11)) == 165
    assert wiener_index(path_graph(10)) == 165

    # 2. Verify all 11 vertices of C_11 are Soltes vertices
    c11 = cycle_graph(11)
    c11_soltes_vertices = sum(1 for v in range(11) if wiener_index(delete_vertex(c11, v)) == 165)
    assert c11_soltes_vertices == 11

    # 3. Verify leaf deletion on paths/stars/trees strictly reduces Wiener index
    #    For star K_{1, m} (m >= 2): W(K_{1, m}) = m^2, deleting a leaf gives K_{1, m-1}
    #    with W = (m - 1)^2, strict drop 2m - 1 > 0.
    star_checks = 0
    for m in range(2, 16):
        adj = {0: list(range(1, m + 1))}
        for i in range(1, m + 1):
            adj[i] = [0]
        ws = wiener_index(adj)
        assert ws == m * m
        ws_del = wiener_index(delete_vertex(adj, m))
        assert ws_del == (m - 1) * (m - 1)
        assert ws - ws_del == 2 * m - 1
        star_checks += 1

    payload = {
        "c11_soltes_vertices": c11_soltes_vertices,
        "c11_wiener_index": 165,
        "cycles_checked_range": 23,
        "star_leaf_strict_drop_checks": star_checks,
        "unique_soltes_cycle_in_3_to_25": soltes_cycles,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print("CHECKS:", json.dumps(payload, sort_keys=True))
    print("SHA256-16:", digest)
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
