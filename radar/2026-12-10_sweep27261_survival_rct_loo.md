# Sweep #27261 — Bias-Reduced Covariate Adjustment for Survival Outcomes in Randomized Controlled Trials with Leave-One-Out (`arXiv:2612.09270`, Cycle #3025)

- **Date:** 2026-12-10
- **Paper:** *Bias-Reduced Covariate Adjustment for Survival Outcomes in Randomized Controlled Trials with Leave-One-Out*, `arXiv:2612.09270` (`Statistics Methodology & Econometrics (stat.ME; econ.EM; stat.AP)`)
- **Contribution:** [#24540 — `contributions/2026-12-10_survival_rct_loo/NOTE.md`](../contributions/2026-12-10_survival_rct_loo/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27166` | **Verifier SHA-256:** `dac0cc1cd7d9a76c62a894fe15e6277c6a992b1dc7c7f907e6a4b0079226bb44`
- **Verification:** **CLEAN PASS** — `python -W error verify_survival_rct_loo.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SurvivalRCTLOO.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering equal-hazard log-rank cancellation, variance AM-GM upper bounds, and binary influence function equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including logrank_variance_amgm_cleared, null_hazard_logrank_zero, and binary_arm_influence_id (ALL_ZERO_BAD)
