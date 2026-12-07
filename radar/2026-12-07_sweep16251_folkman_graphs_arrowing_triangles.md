# Sweep #16251 — Folkman Graphs Arrowing Triangles & K_6-Free Witnesses (`arXiv:2612.06912`, Cycle #1359)

- **Date:** 2026-12-07
- **Paper:** *Existence of Folkman graphs arrowing triangles*, `arXiv:2612.06912` (`math.CO`)
- **Contribution:** [#15204 — `contributions/2026-12-07_folkman_graphs_arrowing_triangles/NOTE.md`](../contributions/2026-12-07_folkman_graphs_arrowing_triangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16281` | **Lemma ID:** `LEM-2026-12-07-333316718`
- **Verification:** **CLEAN PASS** — 8/8 exact backtracking Folkman arrowing & tw<=2 edge-threshold checks pass (SHA-256 `46c34c1f8dd31922f98a89c1c2e9b5728d74ebcfcb2dc279130d95415295fe92`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified by exhaustive backtracking edge-coloring that K_5 !-> (K_3, K_3)^e, K_6 -> (K_3, K_3)^e, and K_6 - e !-> (K_3, K_3)^e.
- Verified Graham's K_6-free 23-edge witness K_8 - C_5 -> (K_3, K_3)^e and Thm6vertex treewidth tw <= 2 edge-threshold arithmetic (2|V|-3).
- Proved 20 zero-import constructive Lean 4.36.0 theorems on edge counts |E(K_8 - C_5)| = 28 - 5 = 23 and treewidth-2 2n-3 threshold bounds.
