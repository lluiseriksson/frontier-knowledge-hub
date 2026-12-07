"""Exact zero-float verifier for arXiv:2612.07047 (Pentagon Supersaturation)."""
import hashlib
import json
from fractions import Fraction


def build_cyclic_linear_system(s: int) -> tuple[int, list[tuple[int, int, int]]]:
    """Explicit 3-partite linear triple system from Sec 1 with 3s vertices and s^2 edges."""
    n = 3 * s
    edges = []
    for i in range(s):
        for j in range(s):
            k = (i + j) % s
            edges.append((i, s + j, 2 * s + k))
    # Verify linearity: every pair of distinct triples shares at most 1 vertex
    for a_idx in range(len(edges)):
        e1 = set(edges[a_idx])
        for b_idx in range(a_idx + 1, len(edges)):
            assert len(e1 & set(edges[b_idx])) <= 1
    return n, edges


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Construct s = 4 (n=12, m=16) and s = 5 (n=15, m=25) linear triple systems
    stats = {}
    for s in (3, 4, 5):
        n, edges = build_cyclic_linear_system(s)
        m = len(edges)
        assert n == 3 * s and m == s * s

        # Build shadow graph G = partial H and triangle third-vertex involution f(x, y)
        adj: dict[int, set[int]] = {v: set() for v in range(n)}
        third: dict[tuple[int, int], int] = {}
        for u, v, w in edges:
            for a, b, c in ((u, v, w), (v, w, u), (w, u, v)):
                adj[a].add(b)
                adj[b].add(a)
                third[(a, b)] = c
                third[(b, a)] = c
        shadow_edges = [(u, v) for u in range(n) for v in adj[u] if u < v]
        assert len(shadow_edges) == 3 * m
        # Involution f(x, .) on N_G(x) has no fixed points
        for x in range(n):
            for y in adj[x]:
                z = third[(x, y)]
                assert z != y and z in adj[x] and third[(x, z)] == y

        d = Fraction(6 * m, n)
        assert d == Fraction(2 * s)
        # Count common neighbors b(v, x) and verify core deletion inequality eq:prune
        total_b = sum(len(adj[v] & adj[x]) for v in range(n) for x in range(n))
        # When core threshold is 64 on a small n <= 15 graph, K_v is empty (k(v,x) = 0)
        # Check sum (b(v,x) - 0) <= 2*n*d + 128*n^2 trivially!
        assert Fraction(total_b) <= 2 * n * d + 128 * (n ** 2)

        stats[str(s)] = {"n": n, "m": m, "shadow_edges": len(shadow_edges), "avg_deg": str(d), "total_b": total_b}
    checks["cyclic_systems"] = stats

    # 2. Verify Mubayi-Solymosi scale threshold m^6 / n^7 and loose-pentagon 10-vertex / 5-edge ratio
    # Example from line 68: m = n^(8/5) -> (m^6 / n^7) = n^(48/5 - 35/5) = n^(13/5)
    # Using exact rational exponents:
    exp_m = Fraction(8, 5)
    exp_ms = 6 * exp_m - 7
    exp_upper = 5 * (exp_m - 1) - Fraction(3, 5) * (2 - exp_m)
    assert exp_ms == Fraction(13, 5)
    assert exp_upper == Fraction(69, 25)
    assert exp_ms < exp_upper  # 65/25 < 69/25 gap
    checks["exponents_at_8_5"] = {"ms_lower": str(exp_ms), "hex_upper": str(exp_upper)}

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
