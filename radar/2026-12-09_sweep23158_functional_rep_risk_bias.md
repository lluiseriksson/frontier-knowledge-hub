# Sweep #23158 — Predictive risk estimation for dimension selection in repeated functional time series (`arXiv:2612.10680`, Cycle #2482)

- **Date:** 2026-12-09
- **Paper:** *Predictive risk estimation for dimension selection in repeated functional time series*, `arXiv:2612.10680` (`Functional Time Series Dimension Selection & Representation Bias (stat.ME)`)
- **Contribution:** [#20987 — `contributions/2026-12-09_functional_rep_risk_bias/NOTE.md`](../contributions/2026-12-09_functional_rep_risk_bias/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22684` | **Verifier SHA-256:** `862d6f02482e4942291f597953c2b452c2bc9199eaa985168225ad7165b4a182`
- **Verification:** **CLEAN PASS** — `python -W error verify_functional_rep_risk_bias.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FunctionalRepRiskBias.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q representation bias b_rep_1 formula, Givens Q^T Q = I_2 norm invariance, and convex subject-mean checks
- Formalized 20 Init-only Lean 4.36.0 theorems including givens_norm_identity, subject_mean_convex_upper, and rep_bias_sign_flip (ALL_ZERO_BAD)
