# Bias-Reduced Covariate Adjustment for Survival Outcomes in Randomized Controlled Trials with Leave-One-Out (`arXiv:2612.09270`)

- **Cycle:** `#3025` | **Contrib:** `#24540` | **Sweep:** `#27261`
- **Opportunity ID:** `OPP-2026-12-10-27166`
- **Domain:** `Statistics Methodology & Econometrics (stat.ME; econ.EM; stat.AP)`
- **Python Verifier (`-W error`):** [`verify_survival_rct_loo.py`](./verify_survival_rct_loo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dac0cc1cd7d9a76c62a894fe15e6277c6a992b1dc7c7f907e6a4b0079226bb44`
- **Lean 4.36.0 Module:** [`SurvivalRCTLOO.lean`](./SurvivalRCTLOO.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unweighted log-rank null hazard cancellation U_LR = 0 eq:main-ulr, log-rank variance AM-GM bound Y_1*Y_0/Y^2 <= 1/4 eq:main-vlr, and binary-arm influence identity O_i^(a) for A in {0,1}.

- Verified 3 exact-Q suites covering equal-hazard log-rank cancellation, variance AM-GM upper bounds, and binary influence function equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including logrank_variance_amgm_cleared, null_hazard_logrank_zero, and binary_arm_influence_id (ALL_ZERO_BAD)
