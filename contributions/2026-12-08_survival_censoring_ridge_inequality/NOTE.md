# Survival analysis with nonrandomly missing censoring times (`arXiv:2612.11229`)

- **Cycle:** `#2225` | **Contrib:** `#18891` | **Sweep:** `#20677`
- **Opportunity ID:** `OPP-2026-12-08-20707`
- **Domain:** `MNAR Survival Analysis & Ridge Dominance (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_survival_censoring_ridge_inequality.py`](./verify_survival_censoring_ridge_inequality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=794dd7352e656ad07241f81fc74bb66e9ab2e1171ec872f8e54e7ac05bd7d036`
- **Lean 4.36.0 Module:** [`lean/SurvivalCensoringRidgeInequality.lean`](./lean/SurvivalCensoringRidgeInequality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MNAR cohort partition completeness w_2 r_2 + w_4 r_4 + w_2(1-r_2) + w_4(1-r_4) = w_2 + w_4 and PSD ridge difference z^{-1} - (z+d)^{-1} >= 0.

- Verified 3 exact-Q negative-cohort partitions confirming censoring weight conservation and positive-definite ridge quadratic gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including cohort_conserved, recNeg_le_total, and ridgeInv_gap_nonneg (ALL_ZERO_BAD)
