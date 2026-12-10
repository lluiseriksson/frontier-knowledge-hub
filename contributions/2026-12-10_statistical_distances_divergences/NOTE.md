# Mathematical Foundations of Statistical Distances and Divergences (`arXiv:2612.09398`)

- **Cycle:** `#2970` | **Contrib:** `#24115` | **Sweep:** `#26761`
- **Opportunity ID:** `OPP-2026-12-10-26666`
- **Domain:** `Statistics Theory & Probability Metrics (math.ST)`
- **Python Verifier (`-W error`):** [`verify_stat_divergences.py`](./verify_stat_divergences.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0391b2793b2537b2aebf83cb01a36f3a6ed1232f6dbedd063e27d6771b637fd1`
- **Lean 4.36.0 Module:** [`StatisticalDistancesDivergences.lean`](./StatisticalDistancesDivergences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete total-variation equivalences TV(P,Q) = (1/2) sum |p-q| = sum (p-q)_+ = 1 - sum min(p,q) thm:tv-equivalent-formulas, Pearson chi-square f-divergence nonnegativity, and IPM triangle inequalities.

- Verified 3 exact-Q suites covering TV L1/min/excess equivalence, Pearson chi-square Jensen nonnegativity, and finite-witness IPM triangle inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including abs_diff_via_min, ipm_sup_pointwise_tri, and jensen_convex_quad_mid (ALL_ZERO_BAD)
