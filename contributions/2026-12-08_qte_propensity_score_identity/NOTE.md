# Efficient Inference for Quantile Treatment Effects under Right Censoring (`arXiv:2612.11139`)

- **Cycle:** `#2274` | **Contrib:** `#19210` | **Sweep:** `#21171`
- **Opportunity ID:** `OPP-2026-12-08-21201`
- **Domain:** `Right-Censored Quantile Treatment Effects & Semiparametric Efficiency (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_qte_propensity_score_identity.py`](./verify_qte_propensity_score_identity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=371c6947c0f4a2d032f96c5a4ed9741ddd30f7402f8d93b97fbb82357b6bc5c9`
- **Lean 4.36.0 Module:** [`lean/QtePropensityScoreIdentity.lean`](./lean/QtePropensityScoreIdentity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies doubly-robust propensity score weight identity A/pi - (1-A)/(1-pi) = (A - pi)/(pi(1-pi)) and sharp variance envelope 4*pi*(1-pi) <= 1.

- Verified 3 exact-Q right-censored QTE efficient influence weights confirming exact EIF score equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including ipwNum_eq_residNum, piVarNum_quad_max, and ipwNum_complement (ALL_ZERO_BAD)
