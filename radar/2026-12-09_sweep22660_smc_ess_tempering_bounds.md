# Sweep #22660 — Information Imbalance Characterises the Sensitivity of Parameter Space Directions from Analysis of Model Sloppiness (`arXiv:2612.10777`, Cycle #2428)

- **Date:** 2026-12-09
- **Paper:** *Information Imbalance Characterises the Sensitivity of Parameter Space Directions from Analysis of Model Sloppiness*, `arXiv:2612.10777` (`SMC Effective Sample Size & Model Sloppiness Information Imbalance (stat.ME)`)
- **Contribution:** [#20554 — `contributions/2026-12-09_smc_ess_tempering_bounds/NOTE.md`](../contributions/2026-12-09_smc_ess_tempering_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22250` | **Verifier SHA-256:** `79775cc0cb4c9216602d4add78f51685be616e7e0051f91f3799e11e694a7c38`
- **Verification:** **CLEAN PASS** — `python -W error verify_smc_ess_tempering_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SmcEssTemperingBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ESS Cauchy-Schwarz enclosure, tempering schedule telescoping, and symmetric information imbalance rank checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ess3_upper_identity, ess3_lower_identity, and temper_telescoping (ALL_ZERO_BAD)
