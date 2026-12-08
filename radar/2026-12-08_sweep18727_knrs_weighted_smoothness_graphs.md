# Sweep #18727 — Weighted-KNRS & KNRS-Smoothness for Generalized Theta, Block & Chordal Graphs (`arXiv:2612.09732`, Cycle #1610)

- **Date:** 2026-12-08
- **Paper:** *Some advances on the Kohayakawa-Nagle-Rodl-Schacht conjecture*, `arXiv:2612.09732` (`Extremal Graph Theory, Graphons & Homomorphism Inequalities (math.CO)`)
- **Contribution:** [#17460 — `contributions/2026-12-08_knrs_weighted_smoothness_graphs/NOTE.md`](../contributions/2026-12-08_knrs_weighted_smoothness_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18757` | **Lemma ID:** `LEM-2026-12-08-333316969`
- **Verification:** **CLEAN PASS** — python -W error verify_knrs_weighted_smoothness_graphs.py -> CHECKS=14/14, OVERALL: ALL PASS; lean -DwarningAsError=true KnrsWeightedSmoothnessGraphs.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `51701082501e2ac1870824bcf2f64ce816f14d9fde4e3440cfeb3cef66d5f259`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q discrete step-graphon verification confirming Reiher quadratic form and t(H, W) >= p^{e(H)} for K_3, C_5, block K_3+K_2, and Lee's 6-vertex/8-edge C_4-ear graph
Exact delta-floor perturbation bound verification (Lemma lem:delta) confirming prod(a_i + delta) - prod(a_i) <= m*delta*(1+delta)^{m-1} across bounded weight vectors
Exact Euler cyclomatic invariant e - v + 1 = 2 across all generalized 3-path theta graphs Theta(l1, l2, l3) and cut-vertex gluing identity
