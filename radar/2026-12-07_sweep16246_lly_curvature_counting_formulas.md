# Sweep #16246 — Exact Combinatorial Lin-Lu-Yau Graph Curvature (`arXiv:2612.06772`, Cycle #1354)

- **Date:** 2026-12-07
- **Paper:** *Lin-Lu-Yau Curvature by Counting: Closed Formulas at Pairs of Vertices*, `arXiv:2612.06772` (`math.CO/math.OC`)
- **Contribution:** [#15199 — `contributions/2026-12-07_lly_curvature_counting_formulas/NOTE.md`](../contributions/2026-12-07_lly_curvature_counting_formulas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16276` | **Lemma ID:** `LEM-2026-12-07-333316713`
- **Verification:** **CLEAN PASS** — 103/103 exact Fraction SPFA Wasserstein transport, alpha-constancy, & T_3xC_4 checks pass (SHA-256 `797ba949ed483ebc1624f6bb96127ea2bda8d74a7a19a2911e8b37bf263d7ba0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Theorem thm:constancy (kappa_LLY = kappa_alpha / (1 - alpha) identical across alpha in {1/2, 2/3, 3/4, 4/5}) for every vertex pair in C_6, Q_3, Petersen, and K_5 via exact integer SPFA min-cost transport.
- Verified Proposition prop:mono (inf_{x,y} kappa_LLY == inf_{x~y} kappa_LLY) and universal distance bound |kappa_LLY(x,y)| <= 2/d(x,y).
- Verified exact curvature kappa_LLY((0,0),(0,2)) = 2/5 at opposite corners of C_4 inside K_{1,3} square C_4.
