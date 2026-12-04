# Sweep #5668 — Deterministic vs Randomized Convex Optimization (`arXiv:2611.37642`, Cycle #414)

- **Date:** 2026-12-04
- **Paper:** *Randomized versus deterministic optimization for convex and symmetric input classes*, `arXiv:2611.37642` (`cs.CC`)
- **Contribution:** [#5504 — `contributions/2026-12-04_convex_symm_opt_gap/NOTE.md`](../contributions/2026-12-04_convex_symm_opt_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5693` | **Lemma ID:** `LEM-2026-12-04-333315774`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `40a7af8b9312dca9aedc605e61919ac42c4bda5f7b2106d3f0fcd928b47da817`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Cauchy-Binet minor expansion det(Q^T M^T M Q) = sum det(M_{I,:}Q)^2 (271/2 <= 4356) and rank-1 border determinant telescoping.
Proved exact index/constant chain C = 32*4*175 = 22400, Remark (2) 11200 <= 22400, and central binomial bounds C(2N,N) < 4^N.
Formalized convex-symmetric midpoint halving, StoN 2n-query transfer, and norm-chain inequalities in 20 pure Lean 4.36.0 theorems (0 Classical.choice).
