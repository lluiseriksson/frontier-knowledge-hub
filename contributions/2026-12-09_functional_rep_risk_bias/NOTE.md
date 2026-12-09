# Predictive risk estimation for dimension selection in repeated functional time series (`arXiv:2612.10680`)

- **Cycle:** `#2482` | **Contrib:** `#20987` | **Sweep:** `#23158`
- **Opportunity ID:** `OPP-2026-12-09-22684`
- **Domain:** `Functional Time Series Dimension Selection & Representation Bias (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_functional_rep_risk_bias.py`](./verify_functional_rep_risk_bias.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=862d6f02482e4942291f597953c2b452c2bc9199eaa985168225ad7165b4a182`
- **Lean 4.36.0 Module:** [`lean/FunctionalRepRiskBias.lean`](./lean/FunctionalRepRiskBias.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact two-mode representation bias numerator 2*a1*a2*lam1, orthogonal Givens projection norm invariance, and subject-weighted mean hull.

- Verified 3 exact-Q representation bias b_rep_1 formula, Givens Q^T Q = I_2 norm invariance, and convex subject-mean checks
- Formalized 20 Init-only Lean 4.36.0 theorems including givens_norm_identity, subject_mean_convex_upper, and rep_bias_sign_flip (ALL_ZERO_BAD)
