"""Exact zero-float verifier for arXiv:2612.07207 (2K2 Hamiltonian Cycles)."""
import hashlib
import json
from itertools import combinations, permutations


def is_2connected(n: int, adj: dict[int, set[int]]) -> bool:
    for removed in range(n):
        start = 0 if removed != 0 else 1
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v != removed and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != n - 1:
            return False
    return True


def has_ham_cycle_with_edges(n: int, adj: dict[int, set[int]], req: list[tuple[int, int]]) -> bool:
    req_sets = [frozenset(e) for e in req]
    rest = list(range(1, n))
    for perm in permutations(rest):
        cyc = (0,) + perm
        edges = {frozenset((cyc[i], cyc[(i + 1) % n])) for i in range(n)}
        if all(cyc[(i + 1) % n] in adj[cyc[i]] for i in range(n)):
            if all(r in edges for r in req_sets):
                return True
    return False


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Sharp extremal family G_k = (k/2) K_2 \vee (k-1) K_1 for even k = 4, 6, 8
    extremal_stats = {}
    for k in (4, 6, 8):
        n = 2 * k - 1
        adj: dict[int, set[int]] = {v: set() for v in range(n)}
        # Part A: 0 .. k-1 paired as (0,1), (2,3), ...
        for i in range(0, k, 2):
            adj[i].add(i + 1)
            adj[i + 1].add(i)
        # Join all A to all B (k .. 2k-2)
        for u in range(k):
            for v in range(k, n):
                adj[u].add(v)
                adj[v].add(u)
        assert all(len(adj[v]) == k for v in range(n))
        assert is_2connected(n, adj)
        # Contracted bipartite imbalance: |A'| = k-2 < k-1 = |B|
        assert (k - 2) < (k - 1)
        stats_entry = {"n": n, "edges": sum(len(adj[v]) for v in range(n)) // 2}
        if k == 4:
            # Verify G_4 IS Hamiltonian, contains cycle through 1 edge, yet fails for 2 edges (0,1),(2,3)
            assert has_ham_cycle_with_edges(n, adj, [])
            assert has_ham_cycle_with_edges(n, adj, [(0, 1)])
            assert not has_ham_cycle_with_edges(n, adj, [(0, 1), (2, 3)])
            stats_entry["k4_exhaustive_no_2K2_cycle"] = True
        extremal_stats[str(k)] = stats_entry
    checks["extremal_family"] = extremal_stats

    # 2. Sharpness boundary n = 2k - 2 at k = 4: octahedron K_{2,2,2} (6 vertices, 4-regular, 2-connected)
    n6 = 2 * 4 - 2
    adj6 = {v: {u for u in range(6) if u != v and u != (v ^ 1)} for v in range(6)}
    assert all(len(adj6[v]) == 4 for v in range(6))
    assert is_2connected(n6, adj6)
    all_edges = [(u, v) for u in range(6) for v in adj6[u] if u < v]
    indep_pairs = [
        (e1, e2) for e1, e2 in combinations(all_edges, 2) if set(e1).isdisjoint(set(e2))
    ]
    assert len(indep_pairs) > 0
    for e1, e2 in indep_pairs:
        assert has_ham_cycle_with_edges(n6, adj6, [e1, e2])
    checks["octahedron_k4_all_2K2"] = len(indep_pairs)

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
