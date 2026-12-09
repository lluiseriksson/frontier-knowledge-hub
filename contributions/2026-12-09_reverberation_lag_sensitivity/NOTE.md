# The SNU-Penn Collaboration I: How Sensitive Are Reverberation-Mapping Lags to Continuum and Transfer-Function Assumptions? (`arXiv:2612.10467`)

- **Cycle:** `#2564` | **Contrib:** `#21454` | **Sweep:** `#23685`
- **Opportunity ID:** `OPP-2026-12-09-23590`
- **Domain:** `Astrophysical Time-Series, Reverberation Mapping & Bayesian Evidence Ratios (stat.ME, astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_reverberation_lag_sensitivity.py`](./verify_reverberation_lag_sensitivity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=30b949cd53a7a2d6dd388a178823af2a13d524121cdd35d6b1ddeff0dae17fd0`
- **Lean 4.36.0 Module:** [`lean/ReverberationLagSensitivity.lean`](./lean/ReverberationLagSensitivity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-way ANOVA continuum lag variance S_C^2 = 2/5, Bayes evidence cocycle/antisymmetry, and symmetric Gaussian mixture zero skewness.

- Verified 3 exact-Q ANOVA lag sensitivity variance, Bayes factor log-ratio cocycle, and symmetric mixture third central moment checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bayes_evidence_antisymm, bayes_evidence_cocycle, and symm_mixture_skewness_zero (ALL_ZERO_BAD)
