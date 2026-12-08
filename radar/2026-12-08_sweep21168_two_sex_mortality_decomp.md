# Sweep #21168 — Coherent Bayesian two-sex mortality forecasts for annuities and retirement ages (`arXiv:2612.11141`, Cycle #2271)

- **Date:** 2026-12-08
- **Paper:** *Coherent Bayesian two-sex mortality forecasts for annuities and retirement ages*, `arXiv:2612.11141` (`Actuarial Two-Sex Mortality Modeling (stat.AP)`)
- **Contribution:** [#19207 — `contributions/2026-12-08_two_sex_mortality_decomp/NOTE.md`](../contributions/2026-12-08_two_sex_mortality_decomp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21198` | **Verifier SHA-256:** `ae58a79185d9c2f5e5d82666a49cfe6be99c907a42c1c2a255431593971227ba`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_sex_mortality_decomp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoSexMortalityDecomp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-sex log-mortality regimes confirming exact sum, gap recovery, and quadratic energy decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including mort_energy_identity, mort_ordering, and covWeightSum_diag (ALL_ZERO_BAD)
