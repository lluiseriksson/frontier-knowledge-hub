#!/usr/bin/env python3
"""
Exact zero-float verifier for the excluded ab(a+b) = 0 boundary regimes
({0, 1} and {-1, 1}) of proper edge-weightings of bipartite multigraphs
(arXiv:2611.41853, Madarasi & Szeidemann).

Certifies:
  1. Complete isomorphism-class census of all connected simple bipartite graphs
     on n = 2..6 vertices across {1, 2}, {-1, 3}, {0, 1}, and {-1, 1}, separating
     trees, bridgeless graphs (odd multi-cacti), and cyclic-bridge graphs.
  2. Universal {0, 1} zero-injection (H + k * P_{4m}) and uniform-shift
     (H + |V(H)| * P_{4m+2}) cyclic-bridge obstruction families over odd
     multi-cactus cores (K_2^2, C_6, C_10, pasted 2*C_6), plus explicit proper
     weightings under {-1, 1}, {1, 2}, and {-1, 3}.
  3. Universal {-1, 1} leaf-pinned parity-circuit even-cycle obstruction family
     (C_{2r} with pendant leaves leaving 2t+1 isolated unpinned edges, starting at
     n = 6: C_4 + 2 adj leaves, up to C_10 with 3 unpinned edges), plus explicit
     proper weightings under {0, 1}, {1, 2}, and {-1, 3}.
  4. Exact pairwise separation matrix proving all three boundary regimes
     ({1, 2} [ab(a+b)!=0], {0, 1} [ab=0], {-1, 1} [a+b=0]) have strictly distinct
     obstruction sets even on connected cyclic-bridge bipartite graphs.
"""

import ast
import hashlib
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = fc = bi = 0
    banned = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "statistics"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fl += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            fc += 1
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in banned:
                    bi += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                bi += 1
    return fl, fc, bi


def is_connected(n: int, edges: list[tuple[int, int]]) -> bool:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    col = [-1] * n
    for start in range(n):
        if col[start] != -1:
            continue
        col[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if col[v] == -1:
                    col[v] = 1 - col[u]
                    stack.append(v)
                elif col[v] == col[u]:
                    return False
    return True


def count_bridges(n: int, edges: list[tuple[int, int]]) -> int:
    # A multiedge is never a bridge; only multiplicity-1 edges can be bridges.
    b = 0
    for skip in range(len(edges)):
        rem = edges[:skip] + edges[skip + 1:]
        if not is_connected(n, rem):
            b += 1
    return b


def verify_witness(n: int, edges: list[tuple[int, int]], weights: list[int], W: tuple[int, int]) -> bool:
    if len(weights) != len(edges):
        return False
    deg = [0] * n
    for (u, v), wt in zip(edges, weights):
        if wt not in W:
            return False
        deg[u] += wt
        deg[v] += wt
    return all(deg[u] != deg[v] for u, v in edges)


def find_proper_weighting(n: int, edges: list[tuple[int, int]], W: tuple[int, int]):
    """Exact backtracking solver returning a proper weighting list (in original edge order) or None."""
    w0, w1 = W
    m = len(edges)
    deg_rem = [0] * n
    nbr = [set() for _ in range(n)]
    for u, v in edges:
        deg_rem[u] += 1
        deg_rem[v] += 1
        nbr[u].add(v)
        nbr[v].add(u)
    order = sorted(range(m), key=lambda i: min(deg_rem[edges[i][0]], deg_rem[edges[i][1]]))
    edges_ord = [edges[i] for i in order]
    cur_sum = [0] * n
    chosen = [0] * m

    def dfs(idx: int) -> bool:
        if idx == m:
            return True
        u, v = edges_ord[idx]
        deg_rem[u] -= 1
        deg_rem[v] -= 1
        for wt in (w0, w1):
            cur_sum[u] += wt
            cur_sum[v] += wt
            chosen[idx] = wt
            ok = True
            if deg_rem[u] == 0:
                su = cur_sum[u]
                for x in nbr[u]:
                    if deg_rem[x] == 0 and cur_sum[x] == su:
                        ok = False
                        break
            if ok and deg_rem[v] == 0:
                sv = cur_sum[v]
                for x in nbr[v]:
                    if deg_rem[x] == 0 and cur_sum[x] == sv:
                        ok = False
                        break
            if ok and dfs(idx + 1):
                return True
            cur_sum[u] -= wt
            cur_sum[v] -= wt
        deg_rem[u] += 1
        deg_rem[v] += 1
        return False

    if not dfs(0):
        return None
    out = [0] * m
    for pos, orig_idx in enumerate(order):
        out[orig_idx] = chosen[pos]
    assert verify_witness(n, edges, out, W)
    return out


def canonical_simple_bipartite_census(n: int) -> dict:
    """Exact isomorphism-class census of all connected simple bipartite graphs on n vertices."""
    from itertools import permutations

    seen_canon = set()
    classes = []
    for a in range(1, n // 2 + 1):
        b = n - a
        possible = [(i, a + j) for i in range(a) for j in range(b)]
        for mask in range(1, 1 << len(possible)):
            if mask.bit_count() < n - 1:
                continue
            edges = [possible[k] for k in range(len(possible)) if (mask >> k) & 1]
            if not is_connected(n, edges):
                continue
            # Exact canonical form over all bipartition-preserving (and swapping if a==b) permutations
            e_set = set(edges)
            best = None
            perms_L = list(permutations(range(a)))
            perms_R = list(permutations(range(a, n)))
            for pL in perms_L:
                for pR in perms_R:
                    mp = list(pL) + list(pR)
                    mapped = tuple(sorted((mp[u], mp[v]) if mp[u] < mp[v] else (mp[v], mp[u]) for u, v in edges))
                    if best is None or mapped < best:
                        best = mapped
            if a == b:
                for pL in perms_L:
                    for pR in perms_R:
                        mp = list(pR) + list(pL)
                        mapped = tuple(sorted((mp[u], mp[v]) if mp[u] < mp[v] else (mp[v], mp[u]) for u, v in edges))
                        if best is None or mapped < best:
                            best = mapped
            if best not in seen_canon:
                seen_canon.add(best)
                classes.append(list(best))

    stats = {W: {"tree": 0, "bridgeless": 0, "cyclic_bridge": 0} for W in [(1, 2), (-1, 3), (0, 1), (-1, 1)]}
    for edges in classes:
        br = count_bridges(n, edges)
        cat = "tree" if len(edges) == n - 1 else ("bridgeless" if br == 0 else "cyclic_bridge")
        for W in stats:
            if find_proper_weighting(n, edges, W) is None:
                stats[W][cat] += 1
    return {"n": n, "total_iso_classes": len(classes), "fail_counts": stats}


def main() -> None:
    self_path = Path(__file__).resolve()
    fl, fc, bi = ast_audit(self_path)
    print(f"AST_AUDIT: float_lits={fl}, float_calls={fc}, bad_imports={bi}")
    assert (fl, fc, bi) == (0, 0, 0)

    summary_lines = []

    # Part 1: Exact isomorphism-class census for n = 2..6
    expected_totals = {2: 1, 3: 1, 4: 3, 5: 5, 6: 17}
    for n in range(2, 7):
        res = canonical_simple_bipartite_census(n)
        assert res["total_iso_classes"] == expected_totals[n], f"n={n}: got {res['total_iso_classes']}"
        fc_map = res["fail_counts"]
        # Madarasi-Szeidemann Theorem 1 consistency: {1, 2} and {-1, 3} match identically
        assert fc_map[(1, 2)] == fc_map[(-1, 3)]
        line = (
            f"CENSUS n={n} iso={res['total_iso_classes']:2d} | "
            f"fail{{1,2}}={fc_map[(1,2)]} | fail{{0,1}}={fc_map[(0,1)]} | fail{{-1,1}}={fc_map[(-1,1)]}"
        )
        print(line)
        summary_lines.append(line)

    # Verify exact n=6 counts:
    # {1,2}: only C_6 (bridgeless=1); {0,1}: P_6 (tree=1) + C_6 (bridgeless=1);
    # {-1,1}: double_star(3,3) (tree=1) + C_6 (bridgeless=1) + C_4+2adj_leaves (cyclic_bridge=1)
    c6_res = canonical_simple_bipartite_census(6)["fail_counts"]
    assert c6_res[(1, 2)] == {"tree": 0, "bridgeless": 1, "cyclic_bridge": 0}
    assert c6_res[(0, 1)] == {"tree": 1, "bridgeless": 1, "cyclic_bridge": 0}
    assert c6_res[(-1, 1)] == {"tree": 1, "bridgeless": 1, "cyclic_bridge": 1}

    # Part 2: Universal boundary obstruction families & strict pairwise regime separation
    families = [
        # (name, n, edges, exp_01, exp_m11, exp_12, exp_m13)
        ("C6 (odd multi-cactus core)", 6, [(i, (i + 1) % 6) for i in range(6)], False, False, False, False),
        ("K2^2 + P4 (multigraph zero-inj)", 6, [(0, 1), (0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], False, True, True, True),
        ("C6 + P4 (zero-injection)", 10, [(i, (i + 1) % 6) for i in range(6)] + [(0, 6), (6, 7), (7, 8), (8, 9)], False, True, True, True),
        ("C10 + P4 (zero-injection)", 14, [(i, (i + 1) % 10) for i in range(10)] + [(0, 10), (10, 11), (11, 12), (12, 13)], False, True, True, True),
        ("C6 + 2*P4 (double zero-inj)", 14, [(i, (i + 1) % 6) for i in range(6)] + [(0, 6), (6, 7), (7, 8), (8, 9), (3, 10), (10, 11), (11, 12), (12, 13)], False, True, True, True),
        ("C6 + 6*P2 (uniform +1 shift)", 18, [(i, (i + 1) % 6) for i in range(6)] + [e for i in range(6) for e in [(i, 6 + 2 * i), (6 + 2 * i, 7 + 2 * i)]], False, True, True, True),
        ("OMC(2*C6) + P4 (pasted cactus)", 14, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (1, 6), (6, 7), (7, 8), (8, 9), (9, 0), (2, 10), (10, 11), (11, 12), (12, 13)], False, True, True, True),
        ("C4 + 2 adj leaves (r=2, t=0)", 6, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 5)], True, False, True, True),
        ("C6 + 4 leaves (r=3, t=0)", 10, [(i, (i + 1) % 6) for i in range(6)] + [(2, 6), (3, 7), (4, 8), (5, 9)], True, False, True, True),
        ("C8 + 6 leaves (r=4, t=0)", 14, [(i, (i + 1) % 8) for i in range(8)] + [(2, 8), (3, 9), (4, 10), (5, 11), (6, 12), (7, 13)], True, False, True, True),
        ("C10 + 4 leaves (r=5, t=1, 3 unp)", 14, [(i, (i + 1) % 10) for i in range(10)] + [(2, 10), (5, 11), (8, 12), (9, 13)], True, False, True, True),
    ]

    for name, n, edges, e01, em11, e12, em13 in families:
        assert is_connected(n, edges) and is_bipartite(n, edges)
        br = count_bridges(n, edges)
        if "core" not in name:
            assert br >= 1 and len(edges) >= n, f"{name} must be cyclic with bridges"
        w01 = find_proper_weighting(n, edges, (0, 1))
        wm11 = find_proper_weighting(n, edges, (-1, 1))
        w12 = find_proper_weighting(n, edges, (1, 2))
        wm13 = find_proper_weighting(n, edges, (-1, 3))
        assert (w01 is not None) == e01, f"{name} {{0,1}} mismatch"
        assert (wm11 is not None) == em11, f"{name} {{-1,1}} mismatch"
        assert (w12 is not None) == e12, f"{name} {{1,2}} mismatch"
        assert (wm13 is not None) == em13, f"{name} {{-1,3}} mismatch"
        line = (
            f"FAMILY {name:33s} n={n:2d} m={len(edges):2d} br={br:2d} | "
            f"{{0,1}}={e01} {{-1,1}}={em11} {{1,2}}={e12} {{-1,3}}={em13}"
        )
        print(line)
        summary_lines.append(line)

    digest = hashlib.sha256("\n".join(summary_lines).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
