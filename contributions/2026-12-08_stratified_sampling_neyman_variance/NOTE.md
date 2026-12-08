# R Packages for Optimal Stratified Sampling: A Comparative Review (`arXiv:2612.11531`)

- **Cycle:** `#2041` | **Contrib:** `#18552` | **Sweep:** `#20048`
- **Opportunity ID:** `OPP-2026-12-08-20078`
- **Domain:** `Survey Sampling Theory & Optimal Allocation (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_stratified_sampling_neyman_variance.py`](./verify_stratified_sampling_neyman_variance.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=9bc529acde09d5b2e0231bb2cd71659a582c96fa3bdcb830368f7174c19ebbed`
- **Lean 4.36.0 Module:** [`lean/StratifiedSamplingNeymanVariance.lean`](./lean/StratifiedSamplingNeymanVariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite-population stratified variance, take-all census zeroing (n_h = N_h => Var = 0), and Cauchy-Schwarz Neyman allocation optimality.

- Verified 5 exact-Q finite-population stratified design variances, census zeroings, and Cauchy-Schwarz Neyman lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including neymanGapNum_nonneg, neyman_proportional_zero_gap, and fpcNum_census_zero (ALL_ZERO_BAD)
