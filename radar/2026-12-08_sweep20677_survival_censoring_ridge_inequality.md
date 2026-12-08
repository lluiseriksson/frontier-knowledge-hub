# Sweep #20677 — Survival analysis with nonrandomly missing censoring times (`arXiv:2612.11229`, Cycle #2225)

- **Date:** 2026-12-08
- **Paper:** *Survival analysis with nonrandomly missing censoring times*, `arXiv:2612.11229` (`MNAR Survival Analysis & Ridge Dominance (stat.ME)`)
- **Contribution:** [#18891 — `contributions/2026-12-08_survival_censoring_ridge_inequality/NOTE.md`](../contributions/2026-12-08_survival_censoring_ridge_inequality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20707` | **Verifier SHA-256:** `794dd7352e656ad07241f81fc74bb66e9ab2e1171ec872f8e54e7ac05bd7d036`
- **Verification:** **CLEAN PASS** — `python -W error verify_survival_censoring_ridge_inequality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SurvivalCensoringRidgeInequality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q negative-cohort partitions confirming censoring weight conservation and positive-definite ridge quadratic gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including cohort_conserved, recNeg_le_total, and ridgeInv_gap_nonneg (ALL_ZERO_BAD)
