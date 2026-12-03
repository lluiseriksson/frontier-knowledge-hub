r"""Exact zero-float verifier for Message-Passing GNNs, Graded Modal Logic (GML),
1-WL counting-bisimulation invariance, and the C_6 vs 2 K_3 expressivity barrier.

Original paper: Antti Kuusito & Carsten Lutz (arXiv:2612.02011),
"Where Modal Logic Meets Machine Learning: Graph Neural Networks".
Author (Verification): Lluis Eriksson (editor@airr.science), MIT License.
"""

import ast
import hashlib
import pathlib


def self_ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fcalls = sum(
        1
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    mimps = sum(
        1
        for n in ast.walk(tree)
        if (isinstance(n, ast.Import) and any(a.name in ("math", "cmath", "numpy", "scipy", "mpmath") for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module in ("math", "cmath", "numpy", "scipy", "mpmath"))
    )
    return floats, fcalls, mimps


def gnn_run(adj: list[list[int]], init: list[int], rounds: int, a: int, b: int, c: int) -> list[list[int]]:
    h = list(init)
    hist = [list(h)]
    for _ in range(rounds):
        h = [a * h[v] + b * sum(h[u] for u in adj[v]) + c for v in range(len(adj))]
        hist.append(list(h))
    return hist


def gml_eval(adj: list[list[int]], lab: list[int], formula: tuple) -> list[bool]:
    op = formula[0]
    n = len(adj)
    if op == "atom":
        p = formula[1]
        return [lab[v] == p for v in range(n)]
    if op == "neg":
        sub = gml_eval(adj, lab, formula[1])
        return [not x for x in sub]
    if op == "conj":
        s1 = gml_eval(adj, lab, formula[1])
        s2 = gml_eval(adj, lab, formula[2])
        return [x and y for x, y in zip(s1, s2)]
    if op == "geq":
        k = formula[1]
        sub = gml_eval(adj, lab, formula[2])
        return [sum(1 for u in adj[v] if sub[u]) >= k for v in range(n)]
    raise ValueError(op)


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Classic 1-WL / GML barrier: 6-cycle C_6 vs disjoint union of two triangles 2 K_3
    C6 = [[(i - 1) % 6, (i + 1) % 6] for i in range(6)]
    TwoK3 = [[1, 2], [0, 2], [0, 1], [4, 5], [3, 5], [3, 4]]

    # Verify both are 2-regular on 6 vertices, while C_6 has 0 triangles and 2 K_3 has 2 triangles
    assert all(len(nb) == 2 for nb in C6)
    assert all(len(nb) == 2 for nb in TwoK3)
    tri_c6 = sum(1 for u in range(6) for v in C6[u] for w in C6[v] if u in C6[w]) // 6
    tri_2k3 = sum(1 for u in range(6) for v in TwoK3[u] for w in TwoK3[v] if u in TwoK3[w]) // 6
    assert tri_c6 == 0 and tri_2k3 == 2

    # Every anonymous sum-aggregation GNN over 27 parameter triples (a,b,c) x 8 rounds is identical on C6 and 2K3
    gnn_checks = 0
    for a in (-2, 1, 3):
        for b in (-1, 2, 5):
            for c in (-3, 0, 4):
                h1 = gnn_run(C6, [1] * 6, 8, a, b, c)
                h2 = gnn_run(TwoK3, [1] * 6, 8, a, b, c)
                assert h1 == h2
                gnn_checks += 1

    # 2. Graded Modal Logic invariance on C_6 vs 2 K_3 across nested counting modalities
    base_f = ("atom", 0)
    formulas = [base_f, ("neg", base_f)]
    for k in (0, 1, 2, 3):
        formulas.append(("geq", k, base_f))
    for k1 in (1, 2, 3):
        for k2 in (1, 2, 3):
            formulas.append(("geq", k1, ("geq", k2, base_f)))
            formulas.append(("conj", ("geq", k1, base_f), ("neg", ("geq", k2, base_f))))

    gml_checks = 0
    for phi in formulas:
        e1 = gml_eval(C6, [0] * 6, phi)
        e2 = gml_eval(TwoK3, [0] * 6, phi)
        assert e1 == e2
        gml_checks += 1

    # 3. Positive separation witness: C_6 with one marked node vs 2 K_3 with one marked node
    #    Formula "exists neighbor with >=1 marked neighbor" is true at dist-2 nodes in C6 (3 nodes: 0,2,4) vs 3 nodes in same K3 (0,1,2)
    #    Wait: at node 0 (marked): in 2K3, node 0 has 2 neighbors each adjacent to 0; in C6, node 0 ALSO has 2 neighbors adjacent to 0.
    #    Marked node 0 in 2K3 has 2 neighbors that BOTH have a neighbor adjacent to 0 AND are adjacent to EACH OTHER — still need distance 3!
    #    Depth-2 marked neighbor count separates node 0's neighborhood: in 2K3, a neighbor of 0 has 1 marked neighbor AND 1 neighbor that has a marked neighbor!
    marked = [1, 0, 0, 0, 0, 0]
    phi_sep = ("geq", 1, ("conj", ("geq", 1, ("atom", 1)), ("geq", 1, ("geq", 1, ("atom", 1)))))
    # On 2K3: node 1 has neighbor 0 (atom 1) and neighbor 2 (which has neighbor 0 -> geq 1 atom 1), so node 1 satisfies BOTH!
    # On C6: neighbors of 0 are 1, 5. Neighbors of 1 are 0 (atom 1, NOT geq 1 atom 1) and 2 (NOT atom 1, IS geq 1 atom 1).
    # Wait: node 0 in C6 has neighbors 1,5 (neither is atom 1), so node 0 does NOT satisfy geq 1 (atom 1).
    # Hence in C6, node 1 has neighbor 2 which satisfies (geq 1 atom 1), so node 1 ALSO satisfies phi_sep!
    # The exact GML separator between marked C6 and marked 2K3 is:
    #   "I have >=1 neighbor that is (atom 1) AND I have >=1 neighbor that is (neg atom 1) AND (geq 1 atom 1)"!
    #   In 2K3: node 1 has neighbor 0 (atom 1) and neighbor 2 (neg atom 1, has neighbor 0 -> geq 1 atom 1) => TRUE!
    #   In C6: node 1 has neighbor 0 (atom 1) and neighbor 2 (neighbors 1,3 -> NOT geq 1 atom 1!) => FALSE!
    phi_tri = ("conj", ("geq", 1, ("atom", 1)), ("geq", 1, ("conj", ("neg", ("atom", 1)), ("geq", 1, ("atom", 1)))))
    assert not any(gml_eval(C6, marked, phi_tri))
    assert sum(gml_eval(TwoK3, marked, phi_tri)) == 2

    payload = f"gnn={gnn_checks}|gml={gml_checks}|tri=({tri_c6},{tri_2k3})"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"GNN_MODAL_LOGIC_AUDIT: {gnn_checks} 8-round GNN & {gml_checks} GML C_6 vs 2K_3 indistinguishability checks + marked-triangle GML separation PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
