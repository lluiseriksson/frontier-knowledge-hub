# Sweep #21171 — Efficient Inference for Quantile Treatment Effects under Right Censoring (`arXiv:2612.11139`, Cycle #2274)

- **Date:** 2026-12-08
- **Paper:** *Efficient Inference for Quantile Treatment Effects under Right Censoring*, `arXiv:2612.11139` (`Right-Censored Quantile Treatment Effects & Semiparametric Efficiency (stat.ME)`)
- **Contribution:** [#19210 — `contributions/2026-12-08_qte_propensity_score_identity/NOTE.md`](../contributions/2026-12-08_qte_propensity_score_identity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21201` | **Verifier SHA-256:** `371c6947c0f4a2d032f96c5a4ed9741ddd30f7402f8d93b97fbb82357b6bc5c9`
- **Verification:** **CLEAN PASS** — `python -W error verify_qte_propensity_score_identity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QtePropensityScoreIdentity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q right-censored QTE efficient influence weights confirming exact EIF score equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including ipwNum_eq_residNum, piVarNum_quad_max, and ipwNum_complement (ALL_ZERO_BAD)
