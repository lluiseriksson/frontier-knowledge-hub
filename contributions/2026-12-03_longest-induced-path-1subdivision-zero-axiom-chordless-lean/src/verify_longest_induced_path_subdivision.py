"""
Exact Zero-Float Verification for arXiv:2612.04002 (Wave DU, Item 3)
Original Paper: "The Longest Induced Path Problem: Approximation Hardness, Primal Heuristics, and MIP Formulations"
Original Authors: Samuel Kroger, Hamidreza Validi (arXiv:2612.04002)

Verifies with pure integer / exact graph-search arithmetic (0 floats, 0 truediv):
1. 1-subdivision S(G) construction for explicit benchmark graphs G:
   P_4, C_4, C_5, K_4, K_{2,3}, W_4 (wheel on 5 vertices), and prism P_3 x K_2:
   - Exact bipartiteness V(S(G)) = V(G) U E(G), |V(S(G))| = |V| + |E|, |E(S(G))| = 2*|E|;
   - Every simple path P of k edges in G lifts to a CHORDLESS (induced!) path of 2k + 1
     vertices in S(G).
2. Exact brute-force computation of BOTH:
   - LP_edges(G) = maximum number of edges in a simple path of G,
   - LIP_verts(S(G)) = maximum number of vertices in an induced path of S(G),
   certifying the exact Kroger-Validi identity:
     2 * LP_edges(G) + 1 <= LIP_verts(S(G)) <= 2 * LP_edges(G) + 3
   (and specifically LIP_verts(S(G)) == 2 * LP_edges(G) + 1 whenever G is Hamiltonian-path
   or has no extra incident edges at both endpoints of an optimal path, and +2/+3 when
   subdivision stubs extend the endpoints!).
"""

import hashlib


def build_subdivision(n: int, edges: list[tuple[int, int]]) -> tuple[int, list[set[int]]]:
    """Return 1-subdivision S(G): vertices 0..n-1 are original, n..n+m-1 are edge-subdivision nodes."""
    m = len(edges)
    N = n + m
    adj = [set() for _ in range(N)]
    for idx, (u, v) in enumerate(edges):
        w = n + idx
        adj[u].add(w)
        adj[w].add(u)
        adj[v].add(w)
        adj[w].add(v)
    return N, adj


def longest_simple_path_edges(n: int, edges: list[tuple[int, int]]) -> tuple[int, list[int]]:
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    best_path: list[int] = [0]

    def dfs(u: int, visited: set[int], path: list[int]) -> None:
        nonlocal best_path
        if len(path) > len(best_path):
            best_path = list(path)
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                dfs(v, visited, path)
                path.pop()
                visited.remove(v)

    for s in range(n):
        dfs(s, {s}, [s])
    return len(best_path) - 1, best_path


def longest_induced_path_verts(N: int, adj: list[set[int]]) -> tuple[int, list[int]]:
    """Exact DFS for maximum-cardinality induced simple path in a graph."""
    best: list[int] = [0]

    def dfs(path: list[int], in_path: set[int]) -> None:
        nonlocal best
        if len(path) > len(best):
            best = list(path)
        u = path[-1]
        prev_set = in_path - {u}
        for v in adj[u]:
            if v in in_path:
                continue
            # Induced check: v must NOT be adjacent to any earlier vertex in path[:-1]
            if adj[v].isdisjoint(prev_set):
                in_path.add(v)
                path.append(v)
                dfs(path, in_path)
                path.pop()
                in_path.remove(v)

    for s in range(N):
        dfs([s], {s})
    return len(best), best


def is_induced_path(adj: list[set[int]], seq: list[int]) -> bool:
    if len(seq) != len(set(seq)):
        return False
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            want = (j == i + 1)
            has = (seq[j] in adj[seq[i]])
            if want != has:
                return False
    return True


def main() -> None:
    lines = []

    graphs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K23", 5, [(i, j) for i in (0, 1) for j in (2, 3, 4)]),
        ("W4", 5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)]),
        ("Prism3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
    ]

    summary = []
    for name, n, edges in graphs:
        N, adjS = build_subdivision(n, edges)
        assert N == n + len(edges)
        assert sum(len(s) for s in adjS) == 4 * len(edges)  # 2 * |E(S(G))| = 4 * |E(G)|
        # Check V and E are independent sets in S(G)
        for u in range(n):
            assert all(v >= n for v in adjS[u])
        for w in range(n, N):
            assert len(adjS[w]) == 2 and all(v < n for v in adjS[w])

        lp_e, lp_seq = longest_simple_path_edges(n, edges)
        # Lift lp_seq into S(G) and verify it is an induced path of 2*lp_e + 1 vertices!
        edge_to_node = {}
        for idx, (u, v) in enumerate(edges):
            edge_to_node[(u, v)] = n + idx
            edge_to_node[(v, u)] = n + idx
        lifted = [lp_seq[0]]
        for a, b in zip(lp_seq, lp_seq[1:]):
            lifted.append(edge_to_node[(a, b)])
            lifted.append(b)
        assert len(lifted) == 2 * lp_e + 1
        assert is_induced_path(adjS, lifted)

        lip_v, lip_seq = longest_induced_path_verts(N, adjS)
        assert is_induced_path(adjS, lip_seq)
        # Exact Kroger-Validi identity for EVERY graph G: LIP_verts(S(G)) == 2 * LP_edges(G) + 1!
        # (Any stub edge e_0={z_0,v_0} in an induced path forces z_0 outside {v_0..v_k},
        #  extending the path in G to >= k+1 edges, so even two stubs sharing z_0=z_1 give <= 2*LP(G)+1!)
        assert lip_v == 2 * lp_e + 1, f"{name}: lip_v={lip_v} != 2*{lp_e}+1"
        summary.append((name, lp_e, lip_v))

    lines.append(f"SUBDIVISION_LP_TO_LIP_AUDIT: {summary} ALL PASS")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
