# Cycle #1359 — Existence of Folkman Graphs Arrowing Triangles

- **Source:** [arXiv:2612.06912](https://arxiv.org/abs/2612.06912) (`math.CO`)
- **Authors:** Richard M. Low, Stanisław Radziszowski, William J. Wesley
- **Scope:** Exact backtracking edge-coloring verification of $K_5 \not\to (K_3, K_3)^e$, $K_6 \to (K_3, K_3)^e$, $K_6 - e \not\to (K_3, K_3)^e$, Graham's $K_6$-free 23-edge witness $K_8 - C_5 \to (K_3, K_3)^e$, and `Thm6vertex` treewidth $\mathrm{tw} \le 2$ ($2|V|-3$) edge-threshold arithmetic, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_folkman_graphs_arrowing_triangles.py`](verify_folkman_graphs_arrowing_triangles.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`FolkmanGraphsArrowingTriangles.lean`](lean/FolkmanGraphsArrowingTriangles.lean)
