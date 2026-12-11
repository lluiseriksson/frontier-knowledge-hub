# TFA: Adapting Tabular Foundation Models for Query Execution Time Prediction (`arXiv:2612.17238`)

- **Cycle:** `#3537` | **Contrib:** `#27652` | **Sweep:** `#30888`
- **Opportunity ID:** `OPP-2026-12-11-30348`
- **Domain:** `Databases (cs.DB)`
- **Python Verifier (`-W error`):** [`verify_tfa_tabular_query_time_prediction.py`](./verify_tfa_tabular_query_time_prediction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=373fa497130a2acd99ba54c61797bebfd1e31faab41878290048ee5a9732d555`
- **Lean 4.36.0 Module:** [`TfaTabularQueryTimePrediction.lean`](./TfaTabularQueryTimePrediction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies TFA symmetric cosh Q-error loss L(eps_q) = (QE_q + QE_q^-1)/2 = 1 + (QE_q - 1)^2 / (2*QE_q) >= 1 (eq:cosh-loss), top-down query operator cardinality ratio targets (eq:operator-targets), and zero-finetuning PTFM residual log-correction (eq:time-correction).

- Verified 3 exact-Q query-prediction suites confirming AM-GM Q-error lower bound >= 1, symmetric inverse invariance, and operator feature aggregation
- Formalized 20 Init-only Lean 4.36.0 theorems including qerror_cosh_loss_ge_one, residual_correction_reconstructs_log, and operator_da_zero_when_unit_ratios (ALL_ZERO_BAD)
