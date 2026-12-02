r"""
verify_cb3_2612_00421.py
Zero-float pure-stdlib verifier for Austin Eide and Paweł Prałat (arXiv:2612.00421),
"Sets in General Position in Binomial Random Graphs".

Audits:
  1. Exact BFS all-pairs shortest paths and exhaustive general-position number gp(G),
     independence number alpha(G), clique number omega(G), and diameter diam(G) on a
     diverse benchmark suite of graphs:
       - Cycles C_4, C_5, C_6, C_7
       - Paths P_4 (diam=3, gp=2=alpha), P_5 (diam=4, gp=2 < alpha=3 -> sharpness witness!)
       - Complete bipartite K_{3,3}, K_{3,4} (diam=2, gp=alpha)
       - Hypercube Q_3 (diam=3, alpha=4, omega=2, gp=4 >= max(alpha, omega))
       - Petersen graph (10 vertices, diam=2, alpha=4, omega=2, gp=6 > alpha=4!)
     Confirming Lemma `lem:small_diameter` (diam <= 3 => EVERY independent set is in
     general position) and unconditional clique GP (every clique is in general position),
     while P_5 (diam = 4) proves the diam <= 3 threshold is sharp.
  2. Exact rational verification of the Theorem `thm:main_theorem` sawtooth exponent
     y_k(x) = 1 - k*x on (1/(2k+1), 1/(2k-1)) for k = 1..50: one-sided limits, exact
     jump discontinuity 1/(2k+1) at x = 1/(2k+1), and symmetric oscillation around 1/2
     with exact half-width 1/(4k+2).
"""

import ast
import hashlib
import pathlib
from collections import deque
from fractions import Fraction


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    forbidden_mods = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "ctypes"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in forbidden_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "eval", "exec"}:
                bad_calls += 1
    return floats, bad_imports, bad_calls


def all_pairs_dist(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    dist = [[-1] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        q = deque([s])
        while q:
            cur = q.popleft()
            for nxt in adj[cur]:
                if dist[s][nxt] == -1:
                    dist[s][nxt] = dist[s][cur] + 1
                    q.append(nxt)
    return dist


def analyze_graph(n: int, edges: list[tuple[int, int]]) -> dict[str, int]:
    dist = all_pairs_dist(n, edges)
    diam = max(dist[u][v] for u in range(n) for v in range(n))
    edge_set = {(u, v) if u < v else (v, u) for u, v in edges}

    # Precompute bad triples: (u, v, w) distinct with d(u,w) == d(u,v) + d(v,w)
    bad_triples: list[tuple[int, int, int]] = []
    for u in range(n):
        for v in range(n):
            if v == u:
                continue
            for w in range(u + 1, n):
                if w == v:
                    continue
                if dist[u][w] == dist[u][v] + dist[v][w]:
                    bad_triples.append((u, v, w))

    alpha = 0
    omega = 0
    gp = 0
    all_ind_are_gp = True
    all_cliq_are_gp = True

    for mask in range(1, 1 << n):
        verts = [i for i in range(n) if (mask >> i) & 1]
        k = len(verts)

        # Check independent set
        is_ind = True
        is_cliq = True
        for i in range(k):
            for j in range(i + 1, k):
                e = (verts[i], verts[j])
                if e in edge_set:
                    is_ind = False
                else:
                    is_cliq = False

        # Check general position
        is_gp = True
        if k >= 3:
            for u, v, w in bad_triples:
                if ((mask >> u) & 1) and ((mask >> v) & 1) and ((mask >> w) & 1):
                    is_gp = False
                    break

        if is_ind:
            if k > alpha:
                alpha = k
            if not is_gp:
                all_ind_are_gp = False
        if is_cliq:
            if k > omega:
                omega = k
            if not is_gp:
                all_cliq_are_gp = False
        if is_gp and k > gp:
            gp = k

    assert all_cliq_are_gp, "Clique failed GP!"
    if diam <= 3:
        assert all_ind_are_gp, "Independent set failed GP despite diam <= 3!"
        assert gp >= max(alpha, omega)

    return {"n": n, "diam": diam, "alpha": alpha, "omega": omega, "gp": gp, "all_ind_gp": int(all_ind_are_gp)}


def petersen_edges() -> list[tuple[int, int]]:
    edges = []
    # Outer 5-cycle: 0-1-2-3-4-0; inner star: 5-7-9-6-8-5; spokes i-(i+5)
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((i, i + 5))
        edges.append((5 + i, 5 + (i + 2) % 5))
    return edges


def hypercube_q3_edges() -> list[tuple[int, int]]:
    edges = []
    for u in range(8):
        for bit in (1, 2, 4):
            v = u ^ bit
            if u < v:
                edges.append((u, v))
    return edges


def main() -> None:
    self_path = pathlib.Path(__file__).resolve()
    floats, bad_imp, bad_call = ast_audit(self_path)
    assert (floats, bad_imp, bad_call) == (0, 0, 0)

    graphs: list[tuple[str, int, list[tuple[int, int]]]] = [
        ("P_4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("P_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("C_6", 6, [(i, (i + 1) % 6) for i in range(6)]),
        ("C_7", 7, [(i, (i + 1) % 7) for i in range(7)]),
        ("K_3_3", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("K_3_4", 7, [(i, 3 + j) for i in range(3) for j in range(4)]),
        ("Q_3", 8, hypercube_q3_edges()),
        ("Petersen", 10, petersen_edges()),
    ]

    results: dict[str, dict[str, int]] = {}
    for name, n, edges in graphs:
        results[name] = analyze_graph(n, edges)

    # Exact assertions on key witnesses
    assert results["P_4"]["diam"] == 3 and results["P_4"]["gp"] == 2 and results["P_4"]["alpha"] == 2
    assert results["P_5"]["diam"] == 4 and results["P_5"]["gp"] == 2 and results["P_5"]["alpha"] == 3
    assert results["P_5"]["all_ind_gp"] == 0  # diam=4 sharpness witness!
    assert results["C_5"]["diam"] == 2 and results["C_5"]["gp"] == 3 and results["C_5"]["alpha"] == 2
    assert results["K_3_3"]["diam"] == 2 and results["K_3_3"]["gp"] == 3
    assert results["K_3_4"]["diam"] == 2 and results["K_3_4"]["gp"] == 4
    assert results["Q_3"]["diam"] == 3 and results["Q_3"]["alpha"] == 4 and results["Q_3"]["gp"] == 4
    assert results["Petersen"]["diam"] == 2 and results["Petersen"]["alpha"] == 4 and results["Petersen"]["gp"] == 6

    # 2. Exact sawtooth exponent arithmetic for k = 1..50
    for k in range(1, 51):
        xk = Fraction(1, 2 * k + 1)
        left_lim = 1 - (k + 1) * xk
        right_lim = 1 - k * xk
        assert left_lim == Fraction(k, 2 * k + 1)
        assert right_lim == Fraction(k + 1, 2 * k + 1)
        assert right_lim - left_lim == xk
        assert right_lim - Fraction(1, 2) == Fraction(1, 4 * k + 2)
        assert Fraction(1, 2) - left_lim == Fraction(1, 4 * k + 2)
        # Midpoint of interval (1/(2k+1), 1/(2k-1)) lies strictly in range
        mid = (Fraction(1, 2 * k + 1) + Fraction(1, 2 * k - 1)) / 2
        ymid = 1 - k * mid
        assert Fraction(k - 1, 2 * k - 1) < ymid < Fraction(k + 1, 2 * k + 1)

    summary = "|".join(f"{name}:d{r['diam']},a{r['alpha']},w{r['omega']},gp{r['gp']}" for name, r in results.items())
    digest = hashlib.sha256(summary.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imp}/{bad_call}")
    print(f"GRAPHS_AUDITED: {len(results)} exact BFS+GP graphs")
    print(f"SHARPNESS_P5: diam={results['P_5']['diam']} alpha={results['P_5']['alpha']} gp={results['P_5']['gp']} (diam<=3 is sharp)")
    print(f"PETERSEN_Q3: Petersen(d=2,a=4,gp=6), Q_3(d=3,a=4,gp=4), C_5(d=2,a=2,gp=3)")
    print("SAWTOOTH_BRANCHES: k=1..50 exact jumps 1/(2k+1) and symmetric half-width 1/(4k+2)")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
