"""Exact-Q verifier for arXiv:2612.09846 (Extremal sigma-irregularity & threshold graphs)."""
from __future__ import annotations

import hashlib
import json


def build_F_nc(n: int, c: int) -> list[tuple[int, int]]:
    # Unique connected c-cyclic sigma-maximizer F_{n,c} for n >= 4, 0 <= c <= n - 2:
    # Star centered at 0 joined to {1..n-1}, plus c edges from vertex 1 to {2..c+1}.
    edges = [(0, i) for i in range(1, n)]
    for i in range(2, c + 2):
        edges.append((1, i))
    return edges


def graph_stats(n: int, edges: list[tuple[int, int]]) -> tuple[int, int, int, int]:
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    M1 = sum(d * d for d in deg)
    sigma = sum((deg[u] - deg[v]) ** 2 for u, v in edges)
    # Count disjoint edge pairs p(H)
    p = 0
    for i in range(len(edges)):
        e1 = set(edges[i])
        for j in range(i + 1, len(edges)):
            if not (e1 & set(edges[j])):
                p += 1
    # Check sigma == sum d_v^3 - 2 sum_{(u,v)} d_u d_v
    sigma_alt = sum(d ** 3 for d in deg) - 2 * sum(deg[u] * deg[v] for u, v in edges)
    assert sigma == sigma_alt
    return len(edges), M1, sigma, p


def check_ali_extremal_formula_and_m1p() -> dict:
    # Check Lemma_M1p: M_1(H) == r*(r + 1) - 2*p(H)
    # AND Ali et al. sigma(F_{n,c}) == (n-1)*(n-2)^2 - 2*c*(2*n - 5) + c^2*(c - 1)
    checked = []
    for n in [4, 5, 6, 7]:
        for c in range(0, n - 1):
            edges = build_F_nc(n, c)
            r, M1, sigma, p = graph_stats(n, edges)
            assert r == n - 1 + c
            assert M1 == r * (r + 1) - 2 * p
            formula = (n - 1) * ((n - 2) ** 2) - 2 * c * (2 * n - 5) + (c * c) * (c - 1)
            assert sigma == formula
            checked.append({"n": n, "c": c, "r": r, "M1": M1, "p": p, "sigma": sigma})
    return {"graphs_verified": len(checked), "sample_7_3": checked[-3]}


def check_kelmans_shift_and_threshold() -> dict:
    # Lemma_Shift: replacing vy -> uy for y in Y = N(v) minus (N(u) u {u})
    # Check M1(G') - M1(G) == 2 * |X| * |Y| and threshold characterization (no induced P4, C4, 2K2)
    # Example on n=5: u=0, v=1 with u adjacent to {2}, v adjacent to {3, 4}, u-v not edge -> X={2}, Y={3,4}
    n = 5
    edges_G = [(0, 2), (1, 3), (1, 4), (2, 3)]  # X = N(0) minus {1} = {2}, Y = N(1) minus {0} = {3,4}
    # Actually 2 is adj to 3 -> N(u) = {2}, N(v) = {3, 4}: X = {2}, Y = {3, 4} (disjoint since uv not in E)
    X = {2}
    Y = {3, 4}
    _, M1_G, sig_G, _ = graph_stats(n, edges_G)
    edges_Gp = [(0, 2), (0, 3), (0, 4), (2, 3)]
    _, M1_Gp, sig_Gp, _ = graph_stats(n, edges_Gp)
    assert M1_Gp - M1_G == 2 * len(X) * len(Y) == 4
    # Check F_{6,2} is threshold (nested neighborhoods)
    edges_F = build_F_nc(6, 2)
    adj = [set() for _ in range(6)]
    for u, v in edges_F:
        adj[u].add(v)
        adj[v].add(u)
    order = sorted(range(6), key=lambda v: len(adj[v]), reverse=True)
    for idx in range(len(order) - 1):
        u, v = order[idx], order[idx + 1]
        assert (adj[v] - {u}).issubset(adj[u])
    return {"delta_M1_shift": M1_Gp - M1_G, "delta_sigma_shift": sig_Gp - sig_G, "F_6_2_nested": True}


def check_cell_differences() -> dict:
    # Verify exact closed-form solution W_n(j, l) to For_CellsDiff:
    # W_n(j+1,l) - W_n(j,l) == 2*n + 4*l - 6*j - 2
    # W_n(j,l+1) - W_n(j,l) == 2*(n - 2 + 2*j - 3*l)
    def w_n(n: int, j: int, l: int) -> int:
        return 2 * n * (j + l) - 3 * j * j + 4 * j * l - 3 * l * l + j - l

    n = 10
    for j in range(1, 5):
        for l in range(0, 4):
            diff_j = w_n(n, j + 1, l) - w_n(n, j, l)
            diff_l = w_n(n, j, l + 1) - w_n(n, j, l)
            assert diff_j == 2 * n + 4 * l - 6 * j - 2
            assert diff_l == 2 * (n - 2 + 2 * j - 3 * l)
    return {"cell_diff_grid_4x4": "verified"}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09846",
        "check_1_ali_m1p": check_ali_extremal_formula_and_m1p(),
        "check_2_kelmans_threshold": check_kelmans_shift_and_threshold(),
        "check_3_cell_differences": check_cell_differences(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
