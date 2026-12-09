# Sweep #23685 — The SNU-Penn Collaboration I: How Sensitive Are Reverberation-Mapping Lags to Continuum and Transfer-Function Assumptions? (`arXiv:2612.10467`, Cycle #2564)

- **Date:** 2026-12-09
- **Paper:** *The SNU-Penn Collaboration I: How Sensitive Are Reverberation-Mapping Lags to Continuum and Transfer-Function Assumptions?*, `arXiv:2612.10467` (`Astrophysical Time-Series, Reverberation Mapping & Bayesian Evidence Ratios (stat.ME, astro-ph.GA)`)
- **Contribution:** [#21454 — `contributions/2026-12-09_reverberation_lag_sensitivity/NOTE.md`](../contributions/2026-12-09_reverberation_lag_sensitivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23590` | **Verifier SHA-256:** `30b949cd53a7a2d6dd388a178823af2a13d524121cdd35d6b1ddeff0dae17fd0`
- **Verification:** **CLEAN PASS** — `python -W error verify_reverberation_lag_sensitivity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReverberationLagSensitivity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ANOVA lag sensitivity variance, Bayes factor log-ratio cocycle, and symmetric mixture third central moment checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bayes_evidence_antisymm, bayes_evidence_cocycle, and symm_mixture_skewness_zero (ALL_ZERO_BAD)
