# Sweep #26761 — Mathematical Foundations of Statistical Distances and Divergences (`arXiv:2612.09398`, Cycle #2970)

- **Date:** 2026-12-10
- **Paper:** *Mathematical Foundations of Statistical Distances and Divergences*, `arXiv:2612.09398` (`Statistics Theory & Probability Metrics (math.ST)`)
- **Contribution:** [#24115 — `contributions/2026-12-10_statistical_distances_divergences/NOTE.md`](../contributions/2026-12-10_statistical_distances_divergences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26666` | **Verifier SHA-256:** `0391b2793b2537b2aebf83cb01a36f3a6ed1232f6dbedd063e27d6771b637fd1`
- **Verification:** **CLEAN PASS** — `python -W error verify_stat_divergences.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StatisticalDistancesDivergences.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering TV L1/min/excess equivalence, Pearson chi-square Jensen nonnegativity, and finite-witness IPM triangle inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including abs_diff_via_min, ipm_sup_pointwise_tri, and jensen_convex_quad_mid (ALL_ZERO_BAD)
