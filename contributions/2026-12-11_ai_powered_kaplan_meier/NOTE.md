# A reliable AI-powered Kaplan-Meier estimator (`arXiv:2612.17321`)

- **Cycle:** `#3470` | **Contrib:** `#27225` | **Sweep:** `#30376`
- **Opportunity ID:** `OPP-2026-12-11-30281`
- **Domain:** `Machine Learning (stat.ML); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ai_powered_kaplan_meier.py`](./verify_ai_powered_kaplan_meier.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9f66760f61b58f8dbd81bfdd4bccf67ba6162efb2586392cb82785dddd43d4d0`
- **Lean 4.36.0 Module:** [`AiPoweredKaplanMeier.lean`](./AiPoweredKaplanMeier.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies control-variate PP-KM equivalence eq:simple-ppKM == eq:ppkm-no-censoring under S_hat = 1 - F_hat (= 61/100 exact), monotone Kaplan-Meier survival product eq:km-failure, and asymptotic CLT variance reduction p sigma_S^2 + sigma_{phi-S}^2 < sigma_KM^2 (thm:pp-clt).

- Verified 3 exact-Q survival-analysis suites confirming PP-KM control-variate algebraic identity, Kaplan-Meier monotone risk steps, and thm:pp-clt variance gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ppkm_identity_no_censoring, km_hazard_step_nonneg, and km_product_monotone_nonneg (ALL_ZERO_BAD)
