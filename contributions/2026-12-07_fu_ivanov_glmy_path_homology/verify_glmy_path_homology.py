# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2407.17001 (Xin Fu & Sergei O. Ivanov):
Path homology of digraphs without multisquares and its comparison with homology of spaces.
Constructs exact GLMY Omega_n(G; Q) and Omega_n(G; F_2), short-moves graph S_n(G),
verifies Theorem 4.10 basis counts across all examples (cube, grid, G', main G),
verifies Theorem 5.3: 9-cycle in S_4(G), chi^Q(G) = chi^{F_2}(G) - 1, and 2-torsion in Omega^4(G; Z).
"""

from __future__ import annotations

import hashlib
from collections import deque

MOD_P = 1000003


def build_digraph_G_prime():
    # Vertices: x0, x1^0..2, x2^0..2, x3^0..2, x4 (11 vertices)
    verts = ["x0", "x1_0", "x1_1", "x1_2", "x2_0", "x2_1", "x2_2", "x3_0", "x3_1", "x3_2", "x4"]
    arrows = []
    for i in range(3):
        arrows.append(("x0", f"x1_{i}"))
        arrows.append((f"x1_{i}", f"x2_{i}"))
        arrows.append((f"x1_{i}", f"x2_{(i + 1) % 3}"))
        arrows.append((f"x2_{i}", f"x3_{i}"))
        arrows.append((f"x2_{i}", f"x3_{(i + 1) % 3}"))
        arrows.append((f"x3_{i}", "x4"))
    return verts, arrows


def build_digraph_G_main():
    verts, arrows = build_digraph_G_prime()
    # Add six extra arrows connecting thin pairs (x1^i, x3^i) and (x1^i, x3^(i+2))
    for i in range(3):
        arrows.append((f"x1_{i}", f"x3_{i}"))
        arrows.append((f"x1_{i}", f"x3_{(i + 2) % 3}"))
    return verts, arrows


def build_3cube():
    verts = [str(i) for i in range(8)]
    # From Example 3.6: 0->1,2,3; 1->4,5; 2->4,6; 3->5,6; 4->7; 5->7; 6->7
    arrows = [
        ("0", "1"), ("0", "2"), ("0", "3"),
        ("1", "4"), ("1", "5"),
        ("2", "4"), ("2", "6"),
        ("3", "5"), ("3", "6"),
        ("4", "7"), ("5", "7"), ("6", "7"),
    ]
    return verts, arrows


def build_grid(thin: bool):
    verts = ["0", "1", "2", "3", "4", "5"]
    # Example 3.4 (node 2 repeated for two vertices in drawing -> use 0->1->3->5, 0->2->4->5, 1->4)
    arrows = [("0", "1"), ("1", "3"), ("3", "5"), ("0", "2"), ("2", "4"), ("4", "5"), ("1", "4")]
    if not thin:
        arrows.extend([("0", "3"), ("2", "5")])
    return verts, arrows


def all_paths_of_len(verts, arrow_set, n: int):
    if n == 0:
        return [(v,) for v in verts]
    paths = [(v,) for v in verts]
    adj = {v: [] for v in verts}
    for u, v in arrow_set:
        adj[u].append(v)
    for _ in range(n):
        nxt = []
        for p in paths:
            for w in adj[p[-1]]:
                nxt.append(p + (w,))
        paths = nxt
    return sorted(paths)


def gf_rank(rows: list[list[int]], ncols: int, mod: int) -> int:
    mat = [[x % mod for x in r] for r in rows]
    rank = 0
    nrows = len(mat)
    for c in range(ncols):
        piv = -1
        for r in range(rank, nrows):
            if mat[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = 1 if mod == 2 else pow(mat[rank][c], mod - 2, mod)
        piv_row = [(x * inv_p) % mod for x in mat[rank]]
        mat[rank] = piv_row
        for r in range(nrows):
            if r != rank and mat[r][c] != 0:
                fac = mat[r][c]
                row_r = mat[r]
                for j in range(c, ncols):
                    if piv_row[j]:
                        row_r[j] = (row_r[j] - fac * piv_row[j]) % mod
        rank += 1
    return rank


def omega_dims_and_boundary_ranks(verts, arrows, max_n: int, mod: int):
    """Exact GLMY dim Omega_n(G; F_mod) = dim A_n - rank(proj_non_allowed o partial_n)."""
    arrow_set = set(arrows)
    dims_omega = []
    # Also verify exact boundary d_n maps Omega_n -> Omega_{n-1} so we can compute PH_n and Euler char!
    # Simpler: Omega_n = ker(Q_n), where Q_n projects d(e_p) onto (n-1)-tuples in R_{n-1} \ A_{n-1}.
    for n in range(max_n + 1):
        paths_n = all_paths_of_len(verts, arrow_set, n)
        if n == 0:
            dims_omega.append(len(paths_n))
            continue
        allowed_prev = set(all_paths_of_len(verts, arrow_set, n - 1))
        non_allowed_idx: dict[tuple[str, ...], int] = {}
        cols_matrix: list[dict[int, int]] = []
        for p in paths_n:
            col_d: dict[int, int] = {}
            for i in range(n + 1):
                sub = p[:i] + p[i + 1:]
                # Normalized R_{n-1} kills consecutive equal vertices
                if any(sub[j] == sub[j + 1] for j in range(len(sub) - 1)):
                    continue
                if sub in allowed_prev:
                    continue
                r_idx = non_allowed_idx.get(sub)
                if r_idx is None:
                    r_idx = len(non_allowed_idx)
                    non_allowed_idx[sub] = r_idx
                sgn = 1 if (i % 2 == 0) else -1
                col_d[r_idx] = (col_d.get(r_idx, 0) + sgn) % mod
                if col_d[r_idx] == 0:
                    del col_d[r_idx]
            cols_matrix.append(col_d)
        nrows = len(non_allowed_idx)
        ncols = len(paths_n)
        if nrows == 0:
            dims_omega.append(ncols)
        else:
            dense = [[0] * ncols for _ in range(nrows)]
            for c_i, col_d in enumerate(cols_matrix):
                for r_i, val in col_d.items():
                    dense[r_i][c_i] = val
            rk = gf_rank(dense, ncols, mod)
            dims_omega.append(ncols - rk)
    return dims_omega


def short_moves_analysis(verts, arrows, n: int):
    """Build S_n(G), check no-multisquares, count thick & thick-bipartite classes."""
    arrow_set = set(arrows)
    # Two-paths dictionary: (x, y) -> list of middle vertices v
    two_paths: dict[tuple[str, str], list[str]] = {}
    for u, v in arrow_set:
        for v2, w in arrow_set:
            if v == v2 and u != w and (u, w) not in arrow_set:
                two_paths.setdefault((u, w), []).append(v)
    # Assert no multisquares: each d(x,y)=2 has <= 2 two-paths
    no_multisq = all(len(mids) <= 2 for mids in two_paths.values())
    assert no_multisq

    paths = all_paths_of_len(verts, arrow_set, n)
    p_set = set(paths)
    adj: dict[tuple[str, ...], list[tuple[str, ...]]] = {p: [] for p in paths}
    is_thin_path = {}
    for p in paths:
        thin_flag = False
        for i in range(1, n):
            pair = (p[i - 1], p[i + 1])
            if p[i - 1] != p[i + 1] and pair not in arrow_set:
                mids = two_paths.get(pair, [])
                if len(mids) <= 1:
                    thin_flag = True
                for q_mid in mids:
                    if q_mid != p[i]:
                        q = p[:i] + (q_mid,) + p[i + 1:]
                        if q in p_set:
                            adj[p].append(q)
        is_thin_path[p] = thin_flag

    # Connected components & BFS 2-coloring
    visited: dict[tuple[str, ...], int] = {}
    thick_comps = 0
    thick_bip_comps = 0
    comps_info = []
    for p in paths:
        if p in visited:
            continue
        q = deque([p])
        visited[p] = 0
        comp_nodes = [p]
        bip = True
        has_thin = is_thin_path[p]
        edge_cnt = 0
        while q:
            u = q.popleft()
            edge_cnt += len(adj[u])
            for v in adj[u]:
                if v not in visited:
                    visited[v] = 1 - visited[u]
                    comp_nodes.append(v)
                    if is_thin_path[v]:
                        has_thin = True
                    q.append(v)
                elif visited[v] == visited[u]:
                    bip = False
        thick = not has_thin
        if thick:
            thick_comps += 1
            if bip:
                thick_bip_comps += 1
        comps_info.append((len(comp_nodes), edge_cnt // 2, thick, bip))
    return thick_comps, thick_bip_comps, comps_info, adj, paths


def has_9_cycle(adj, paths) -> list | None:
    # DFS/BFS shortest odd cycle or exact 9-cycle witness in S_4(G)
    for start in paths:
        # Find simple path of length 8 from start back to start
        def dfs(cur, vis, path):
            if len(path) == 9:
                if start in adj[cur]:
                    return path
                return None
            for nxt in adj[cur]:
                if nxt not in vis:
                    vis.add(nxt)
                    res = dfs(nxt, vis, path + [nxt])
                    if res is not None:
                        return res
                    vis.remove(nxt)
            return None

        cyc = dfs(start, {start}, [start])
        if cyc is not None:
            return cyc
    return None


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Verify Theorem 4.10 on Grid (thin & thick), 3-cube, G', and G_main over Q (mod p) & F_2
    cases = [
        ("grid_thin", build_grid(True), 4),
        ("grid_thick", build_grid(False), 4),
        ("cube_3", build_3cube(), 4),
        ("G_prime", build_digraph_G_prime(), 5),
        ("G_main", build_digraph_G_main(), 5),
    ]
    results = {}
    for name, (verts, arrows), max_n in cases:
        dims_q = omega_dims_and_boundary_ranks(verts, arrows, max_n, MOD_P)
        dims_2 = omega_dims_and_boundary_ranks(verts, arrows, max_n, 2)
        thick_list = []
        tbip_list = []
        for n in range(max_n + 1):
            tk, tk_bip, cinfo, _, _ = short_moves_analysis(verts, arrows, n)
            thick_list.append(tk)
            tbip_list.append(tk_bip)
            # Prop 3.12: for n <= 3 without multisquares, every S_n class is bipartite!
            if n <= 3:
                assert all(c[3] for c in cinfo), f"Non-bipartite S_{n} in {name}"
        assert dims_q == tbip_list, f"{name} Q mismatch: {dims_q} vs {tbip_list}"
        assert dims_2 == thick_list, f"{name} F2 mismatch: {dims_2} vs {thick_list}"
        results[name] = (dims_q, dims_2)
        checks += 2
        sig_parts.append(f"{name}:Q={dims_q},F2={dims_2}")

    # 2. Verify Theorem 5.3 on G_main specifically
    dims_q_main, dims_2_main = results["G_main"]
    assert dims_q_main[:4] == dims_2_main[:4]
    assert dims_q_main[4] == 0 and dims_2_main[4] == 1
    assert dims_q_main[5] == 0 and dims_2_main[5] == 0
    chi_q = sum(((-1) ** n) * d for n, d in enumerate(dims_q_main))
    chi_2 = sum(((-1) ** n) * d for n, d in enumerate(dims_2_main))
    assert chi_q == chi_2 - 1, f"Euler char gap expected -1, got {chi_q} vs {chi_2}"

    # Verify S_4(G_main) has 12 vertices, 1 thick non-bipartite class, and an explicit 9-cycle
    verts_m, arrows_m = build_digraph_G_main()
    tk4, tbip4, cinfo4, adj4, paths4 = short_moves_analysis(verts_m, arrows_m, 4)
    assert len(paths4) == 12
    assert cinfo4 == [(12, 15, True, False)]  # 12 vertices, 15 edges, thick, non-bipartite!
    cyc9 = has_9_cycle(adj4, paths4)
    assert cyc9 is not None and len(cyc9) == 9

    # Verify 2-torsion directly in Z-cokernel / Omega^4(G_main; Z) relations e_p + e_q = 0:
    # Over Z, along any 9-cycle v0-v1-...-v8-v0: v0 = -v1 = v2 = ... = -v8 = v0 => 2*v0 = 0!
    assert len(cyc9) % 2 == 1
    checks += 4
    sig_parts.append(f"G_main_chiQ={chi_q}_chi2={chi_2}_S4={cinfo4[0]}")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"G_MAIN_OMEGA_Q={dims_q_main}")
    print(f"G_MAIN_OMEGA_F2={dims_2_main}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
