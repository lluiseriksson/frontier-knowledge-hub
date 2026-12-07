# Sweep #16222 — Linking Graphs & Tensor Factorization of Matroids (`arXiv:2612.07536`, Cycle #1330)

- **Date:** 2026-12-07
- **Paper:** *Linking Graphs and Unique Tensor Factorization of Matroids*, `arXiv:2612.07536` (`math.CO`)
- **Contribution:** [#15175 — `contributions/2026-12-07_huang_liang_wang_matroid_tensor/NOTE.md`](../contributions/2026-12-07_huang_liang_wang_matroid_tensor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16252` | **Lemma ID:** `LEM-2026-12-07-333316689`
- **Verification:** **CLEAN PASS** — 10/10 exact F_5-matroid circuit, Kronecker tensor, and Cartesian linking-graph checks pass (SHA-256 `17790888f5528d30a1ca7e38930ce84af128539a9bc7b03e219cdf9d83cafae4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Computed exact F_5 circuits of U_{2,3}, U_{2,4}, U_{3,4} and Kronecker products U_{2,3} otimes U_{2,3}, U_{2,3} otimes U_{2,4}, U_{2,3} otimes U_{3,4}.
- Filtered chains of strictly smaller intersecting circuits to extract linking circuits and linking graphs Gamma(P) directly.
- Verified thm:linking-graph-intro edge-for-edge: Gamma(M_1 otimes M_2) == Gamma(M_1) square Gamma(M_2) across all three products.
