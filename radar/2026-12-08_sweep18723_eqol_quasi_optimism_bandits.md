# Sweep #18723 — EQOL Capped Quadratic Exploration, Complete-the-Square Residual & Ellipsoid Radius (`arXiv:2612.09742`, Cycle #1606)

- **Date:** 2026-12-08
- **Paper:** *Linear Contextual Bandits with Quasi-Optimism*, `arXiv:2612.09742` (`Statistical Learning Theory & Contextual Bandits (cs.LG, stat.ML)`)
- **Contribution:** [#17456 — `contributions/2026-12-08_eqol_quasi_optimism_bandits/NOTE.md`](../contributions/2026-12-08_eqol_quasi_optimism_bandits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18753` | **Lemma ID:** `LEM-2026-12-08-333316965`
- **Verification:** **CLEAN PASS** — python -W error verify_eqol_quasi_optimism_bandits.py -> CHECKS=453/453, OVERALL: ALL PASS; lean -DwarningAsError=true EqolQuasiOptimismBandits.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `d3fbb0800907cd8561d6dc1a35c0dfd01231f216db2422e4abd8eaf2317b39f6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive exact Q verification of Lemma lem:quasi-compensation and complete-the-square identity 4*c1*(beta*z - c1*z^2) = beta^2 - (2*c1*z - beta)^2 <= beta^2 across 453 grid tuples
Constructive non-optimism witness showing EQOL bonus 1/16 drops strictly below LinUCB confidence radius 1/2 while remaining rigorously compensated by residual beta^2/(4*c1)
Exact geometric identity actionRadius(c1, c2, z) * z == min(c1*z^2, c2*z) linking quadratic/linear branches to action-dependent ellipsoids and balanced schedule D_T*c1 == T*beta^2/c1
