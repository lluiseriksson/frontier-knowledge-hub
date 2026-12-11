# Sweep #30376 — A reliable AI-powered Kaplan-Meier estimator (`arXiv:2612.17321`, Cycle #3470)

- **Date:** 2026-12-11
- **Paper:** *A reliable AI-powered Kaplan-Meier estimator*, `arXiv:2612.17321` (`Machine Learning (stat.ML); Machine Learning (cs.LG)`)
- **Contribution:** [#27225 — `contributions/2026-12-11_ai_powered_kaplan_meier/NOTE.md`](../contributions/2026-12-11_ai_powered_kaplan_meier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30281` | **Verifier SHA-256:** `9f66760f61b58f8dbd81bfdd4bccf67ba6162efb2586392cb82785dddd43d4d0`
- **Verification:** **CLEAN PASS** — `python -W error verify_ai_powered_kaplan_meier.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AiPoweredKaplanMeier.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q survival-analysis suites confirming PP-KM control-variate algebraic identity, Kaplan-Meier monotone risk steps, and thm:pp-clt variance gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ppkm_identity_no_censoring, km_hazard_step_nonneg, and km_product_monotone_nonneg (ALL_ZERO_BAD)
