# Sweep #11425 — K-Theory Isomorphism Between Geometric and Ghostly Ideals for l^p-Coarsely Embeddable Spaces (`arXiv:2511.22438`, Cycle #983)

- **Date:** 2026-12-06
- **Paper:** *K-theory of ghostly ideals for l^p-coarsely embeddable spaces*, `arXiv:2511.22438` (`Coarse Geometry, Roe Algebras & Index Theory`)
- **Contribution:** [#10763 — `contributions/2026-12-06_guo_li_wang_ghostly_ideals_lp_coarse/NOTE.md`](../contributions/2026-12-06_guo_li_wang_ghostly_ideals_lp_coarse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11455` | **Lemma ID:** `LEM-2026-12-06-333316342`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_guo_li_wang_ghostly_ideals_lp_coarse.py`, `-W error`, 6084 checks) + Lean 4.36.0 (`GuoLiWangGhostlyIdealsLpCoarse.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `37f813231c54f42a9c9bf58452ff1c7365b1872092d3a9018d0b4158730f44b1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Geometric vs Ghostly Ideal Equivalence (Theorem 1.1): proves K_*(I(X,U)) ~ K_*(G(X,U)) by reducing to sparse subspaces and comparing ideals inside twisted l^p Roe algebras.
- Relative/Maximal CBC & ONL_{P_Fin} (Corollaries 1.2-1.4): resolves relative and maximal coarse Baum-Connes conjectures for all pairs (X, Y) and proves finite-rank projection operator norm localization.
