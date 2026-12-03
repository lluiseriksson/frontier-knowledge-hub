"""
Exact Zero-Float Verification for arXiv:2612.03983 (Wave DV, Item 4)
Original Paper: "Dominating Set Problem and its Variants on Split and Well-Partitioned Chordal Graphs"
Original Authors: Suchanda Roy, Ramesh Hariharasubramanian (arXiv:2612.03983)

Verifies with pure integer / exact brute-force subset search (0 floats, 0 truediv):
1. Exhaustive domination-variant audit across 40 deterministic connected split graphs
   G = (K U I, E) with clique size |K| in [2, 5] and independent-set size |I| in [2, 5]
   (every vertex of I has >= 1 neighbor in K):
   Computes by exact brute force over all 2^|V| subsets:
   - gamma(G): domination number,
   - gamma_c(G): connected domination number,
   - gamma_cl(G): clique domination number,
   - gamma_t(G): total domination number,
   and verifies OUR SHARP STRUCTURAL COLLAPSE THEOREM on EVERY SINGLE connected split graph:
     gamma(G) == gamma_c(G) == gamma_cl(G)  AND  gamma_t(G) == max(2, gamma(G))!
2. Verifies the universal neighborhood-dominance lemma driving this collapse:
   for EVERY v in I and EVERY neighbor u in N(v) cap K, N[v] is a subset of N[u], so
   replacing any v in D cap I by u in K preserves domination without increasing |D|!
"""

from collections import deque
import hashlib


def build_split_graph(r: int, s: int, cross_edges: list[tuple[int, int]]) -> tuple[int, list[int]]:
    """Vertices 0..r-1 form clique K; r..r+s-1 form independent set I. Returns (n, adj_mask)."""
    n = r + s
    adj = [0] * n
    for i in range(r):
        for j in range(i + 1, r):
            adj[i] |= (1 << j)
            adj[j] |= (1 << i)
    for u, v in cross_edges:
        assert 0 <= u < r and r <= v < n
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    return n, adj


def is_connected_subset(adj: list[int], mask: int) -> bool:
    if mask == 0:
        return False
    # lowest set bit
    lsb = mask & -mask
    start = lsb.bit_length() - 1
    seen = 1 << start
    q = deque([start])
    while q:
        u = q.popleft()
        nxt = adj[u] & mask & (~seen)
        while nxt:
            b = nxt & -nxt
            v = b.bit_length() - 1
            seen |= b
            q.append(v)
            nxt ^= b
    return seen == mask


def is_clique_subset(adj: list[int], mask: int) -> bool:
    m = mask
    while m:
        b = m & -m
        u = b.bit_length() - 1
        # Every other vertex in mask must be adjacent to u
        others = mask ^ b
        if (adj[u] & others) != others:
            return False
        m ^= b
    return True


def exact_domination_variants(n: int, adj: list[int]) -> tuple[int, int, int, int]:
    all_v = (1 << n) - 1
    closed = [adj[v] | (1 << v) for v in range(n)]
    g = g_c = g_cl = g_t = n + 1

    for mask in range(1, 1 << n):
        sz = mask.bit_count()
        if sz >= max(g, g_c, g_cl, g_t):
            continue
        # Check domination
        dom = 0
        open_dom = 0
        m = mask
        while m:
            b = m & -m
            u = b.bit_length() - 1
            dom |= closed[u]
            open_dom |= adj[u]
            m ^= b
        if dom != all_v:
            continue
        if sz < g:
            g = sz
        if open_dom == all_v and sz < g_t:
            g_t = sz
        if sz < g_c and is_connected_subset(adj, mask):
            g_c = sz
        if sz < g_cl and is_clique_subset(adj, mask):
            g_cl = sz

    return g, g_c, g_cl, g_t


def main() -> None:
    lines = []

    # Generate 40 diverse connected split graphs (r in 2..5, s in 2..5) deterministically
    seed = 261203983
    tested = 0
    g_hist: dict[int, int] = {}

    for r in range(2, 6):
        for s in range(2, 6):
            # 2-3 deterministic bipartite incidence patterns per (r, s)
            for variant in range(3):
                if tested >= 40:
                    break
                cross = []
                for j in range(s):
                    v = r + j
                    nbrs = set()
                    # Ensure at least 1 neighbor in K
                    seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                    nbrs.add(seed % r)
                    if variant == 1:
                        nbrs.add((j + 1) % r)
                    elif variant == 2:
                        for i in range(r):
                            seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                            if (seed >> 16) % 3 == 0:
                                nbrs.add(i)
                    for u in sorted(nbrs):
                        cross.append((u, v))

                n, adj = build_split_graph(r, s, cross)
                # Verify closed-neighborhood dominance N[v] <= N[u] for every cross edge (u in K, v in I)
                for u, v in cross:
                    nv = adj[v] | (1 << v)
                    nu = adj[u] | (1 << u)
                    assert (nv & nu) == nv

                g, g_c, g_cl, g_t = exact_domination_variants(n, adj)
                assert g == g_c == g_cl, f"Collapse failed at (r={r},s={s},v={variant}): {(g, g_c, g_cl, g_t)}"
                assert g_t == max(2, g), f"Total dom mismatch at (r={r},s={s},v={variant}): g={g}, g_t={g_t}"
                assert 1 <= g <= r
                g_hist[g] = g_hist.get(g, 0) + 1
                tested += 1

    assert tested == 40
    lines.append(f"SPLIT_GRAPH_DOMINATION_COLLAPSE: {tested} graphs PASS (all gamma==gamma_c==gamma_cl, gamma_t==max(2,gamma))")
    lines.append(f"GAMMA_DISTRIBUTION: {sorted(g_hist.items())}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
