"""
Exact zero-float verification for arXiv:2612.04105 (Wave EA, Item 5).
Original Paper: "The kappa * rho^2 = 1 Threshold: Noise Breaks the Birthday Scale"
Original Authors: Mingda Wan, Liuming Xu (arXiv:2612.04105)

Verifies with pure-stdlib exact rational/combinatorial arithmetic (AST 0/0/0):
1. Exact Z_2 spin-marginalization law on finite bipartite multigraphs (unions of K matchings):
     (1 / 2^V) * sum_{sigma in {+-1}^V} prod_{e=(u,v) in E} (1 + rho * y_e * sigma_u * sigma_v)
       == sum_{H subset E, H Eulerian} rho^{|H|} * prod_{e in H} y_e
   verifying exact cancellation of every non-Eulerian edge subset across multiple graphs
   (C_4, C_6, K_{2,3}, and 3-matching bipartite multigraphs) and sign vectors y in {+-1}^E!
2. Exact Eulerian subspace cardinality |Eulerian(G)| == 2^{|E| - |V| + c(G)} (cycle-space dimension)
   and exact even-length parity of EVERY Eulerian subgraph of a bipartite multigraph.
3. Exact second-moment / chi-squared divergence identity:
     E_{y ~ Unif({+-1}^E)} [ (dP/dQ)(y)^2 ] == sum_{H subset E, H Eulerian} rho^{2*|H|}
   verified exhaustively over all 2^{|E|} edge-sign outcomes y!
4. Exact kappa * rho^2 = 1 geometric-series threshold:
   partial sums S_m(x) = sum_{k=0}^{m-1} x^k satisfy (1 - x) * S_m(x) = 1 - x^m,
   converging to 1/(1 - x) for x = kappa*rho^2 < 1 and diverging >= m for x >= 1.
"""

import hashlib
from fractions import Fraction


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    return len({find(i) for i in range(n)})


def eulerian_subsets(n: int, edges: list[tuple[int, int]]) -> list[int]:
    m = len(edges)
    res = []
    for mask in range(1 << m):
        deg = [0] * n
        for i, (u, v) in enumerate(edges):
            if (mask >> i) & 1:
                deg[u] ^= 1
                deg[v] ^= 1
        if all(d == 0 for d in deg):
            res.append(mask)
    return res


def main() -> None:
    # Test graphs: (name, n_verts, left_size, edges) — all bipartite (u < left_size <= v)
    graphs = [
        ("C4_2match", 4, 2, [(0, 2), (1, 3), (0, 3), (1, 2)]),
        ("Bip_3match_n2", 4, 2, [(0, 2), (1, 3), (0, 3), (1, 2), (0, 2), (1, 3)]),  # 3 matchings (multi-edges!)
        ("C6_2match", 6, 3, [(0, 3), (1, 4), (2, 5), (0, 4), (1, 5), (2, 3)]),
        ("K23_bip", 5, 2, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
    ]

    rho = Fraction(1, 3)
    graph_stats = []

    for name, n, left_sz, edges in graphs:
        m = len(edges)
        for u, v in edges:
            assert u < left_sz <= v  # Bipartite check
        c = count_components(n, edges)
        eul = eulerian_subsets(n, edges)
        # 1. Exact cycle-space cardinality 2^{|E| - |V| + c}
        assert len(eul) == (1 << (m - n + c)), f"Eulerian count fail on {name}"
        # 2. Every Eulerian subset of a bipartite multigraph has EVEN edge count
        for mask in eul:
            assert mask.bit_count() % 2 == 0

        # 3. Exhaustive spin marginalization == Eulerian expansion for 3 distinct sign vectors y
        test_ys = [
            [1] * m,
            [(-1) ** i for i in range(m)],
            [-1 if i == 0 else 1 for i in range(m)],
        ]
        for y in test_ys:
            lhs = Fraction(0)
            for smask in range(1 << n):
                sig = [1 if ((smask >> v) & 1) == 0 else -1 for v in range(n)]
                prod = Fraction(1)
                for i, (u, v) in enumerate(edges):
                    prod *= Fraction(1) + rho * y[i] * sig[u] * sig[v]
                lhs += prod
            lhs /= (1 << n)

            rhs = Fraction(0)
            for mask in eul:
                k = mask.bit_count()
                ysign = 1
                for i in range(m):
                    if (mask >> i) & 1:
                        ysign *= y[i]
                rhs += (rho ** k) * ysign
            assert lhs == rhs, f"Marginalization fail on {name}"

        # 4. Exhaustive second moment E_0[(dP/dQ)^2] == sum_{H Eulerian} rho^{2*|H|}
        chi2_lhs = Fraction(0)
        for ymask in range(1 << m):
            y = [1 if ((ymask >> i) & 1) == 0 else -1 for i in range(m)]
            lr = Fraction(0)
            for mask in eul:
                k = mask.bit_count()
                ysign = 1
                for i in range(m):
                    if (mask >> i) & 1:
                        ysign *= y[i]
                lr += (rho ** k) * ysign
            chi2_lhs += lr * lr
        chi2_lhs /= (1 << m)
        chi2_rhs = sum((rho ** (2 * mask.bit_count()) for mask in eul), Fraction(0))
        assert chi2_lhs == chi2_rhs, f"Chi2 fail on {name}"

        graph_stats.append(f"{name}:{len(eul)}")

    # 5. Exact kappa * rho^2 = 1 geometric-series threshold
    for x in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        for m_pow in range(1, 12):
            sm = sum((x ** k for k in range(m_pow)), Fraction(0))
            assert (Fraction(1) - x) * sm == Fraction(1) - (x ** m_pow)
            assert sm < Fraction(1) / (Fraction(1) - x)
    for x in (Fraction(1), Fraction(5, 4), Fraction(2)):
        for m_pow in range(1, 12):
            sm = sum((x ** k for k in range(m_pow)), Fraction(0))
            assert sm >= m_pow

    payload = f"graphs={','.join(graph_stats)}|bipartite_even=True|chi2_exact=True|thresh_krho2=1"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
