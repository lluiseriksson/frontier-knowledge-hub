# Sweep #12427 — Chaiser (arXiv:2507.05425): Minimal Dim-4 Bott-Manifold Counterexample to HK-Conjecture (`arXiv:2507.05425`, Cycle #1095)

- **Date:** 2026-12-06
- **Paper:** *A Low-Dimensional Counterexample to the HK-Conjecture*, `arXiv:2507.05425` (`math.KT`)
- **Contribution:** [#11631 — `contributions/2026-12-06_chaiser_hk_conjecture_dim4_bott_odometer/NOTE.md`](../contributions/2026-12-06_chaiser_hk_conjecture_dim4_bott_odometer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12457` | **Lemma ID:** `LEM-2026-12-06-333316454`
- **Verification:** **CLEAN PASS** — 41 zero-float exact-F2/Z checks pass (SHA-256 `9500707b060fe0cf127ffdf12e1ac6ef85aca60870b4cf33f001b3d1cb5fc7e7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact F_2 Bott relation reductions showing x_4^4 = x_1x_2x_3x_4 != 0 in H^4(Y; F_2) for both Bott manifolds #12 and #6 while lower x_j^4 vanish on #12.
Confirmed torsion order match (|T|=16) with exponent separation (exp 4 vs 2) and Epstein-Shub expansive self-cover scaling |k|F|+1| > 1.
Formalized 20 constructive Lean 4.36.0 theorems covering sharp d <= 3 vs d >= 4 threshold, Bott col rank r+t=4, and Kunneth 2^{n-1} scaling.
