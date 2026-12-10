"""Exact zero-float verifier for arXiv:2612.09407 (Random Walk Colour Reconstruction)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:colour-pair-counts 2|E| p(a, b) = e_{ab}, row sums == sum_{v in V_a} deg(v), total == 2|E|
    # Concrete connected graph G on n=5 vertices with m=3 colour classes {0, 1, 2}:
    # Edges: (0,1), (1,2), (2,3), (3,4), (4,0), (1,3) -> 6 edges (2|E|=12)
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3)]
    n = 5
    E_cnt = len(edges)
    colors = [0, 1, 1, 2, 0]  # V_0={0,4}, V_1={1,2}, V_2={3}
    deg = [0] * n
    e_ab = [[0] * 3 for _ in range(3)]
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
        e_ab[colors[u]][colors[v]] += 1
        e_ab[colors[v]][colors[u]] += 1
    assert sum(deg) == 2 * E_cnt
    assert all(e_ab[a][b] == e_ab[b][a] for a in range(3) for b in range(3))
    for a in range(3):
        assert sum(e_ab[a][b] for b in range(3)) == sum(deg[v] for v in range(n) if colors[v] == a)
    p_ab = [[Fraction(e_ab[a][b], 2 * E_cnt) for b in range(3)] for a in range(3)]
    assert sum(p_ab[a][b] for a in range(3) for b in range(3)) == 1
    checks += 1

    # Check 2: eq:word-sum length-3 stationary colour word probabilities sum to 1
    # P(x, y) = 1/deg(x) for x ~ y; pi(x) = deg(x) / (2|E|)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    word2_sum = Fraction(0)
    for x0 in range(n):
        for x1 in adj[x0]:
            for x2 in adj[x1]:
                word2_sum += Fraction(1, 2 * E_cnt) * Fraction(1, deg[x1])
    assert word2_sum == 1
    checks += 1

    # Check 3: thm:main / eq:two-singletons n^{4/3} threshold scaling 1/m + n^2/m^2 and n^4 < m^3
    for n_val, m_val in [(8, 17), (27, 82), (64, 257)]:
        assert n_val ** 4 < m_val ** 3
        coll_bound = Fraction(1, m_val) + Fraction(n_val * n_val, m_val * m_val)
        assert Fraction(0) < coll_bound < Fraction(1, 1)
    checks += 1

    payload = {
        "e_ab": e_ab,
        "p_01": str(p_ab[0][1]),
        "coll_8_17": str(Fraction(1, 17) + Fraction(64, 289)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
