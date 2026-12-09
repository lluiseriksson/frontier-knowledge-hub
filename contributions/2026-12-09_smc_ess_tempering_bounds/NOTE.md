# Information Imbalance Characterises the Sensitivity of Parameter Space Directions from Analysis of Model Sloppiness (`arXiv:2612.10777`)

- **Cycle:** `#2428` | **Contrib:** `#20554` | **Sweep:** `#22660`
- **Opportunity ID:** `OPP-2026-12-09-22250`
- **Domain:** `SMC Effective Sample Size & Model Sloppiness Information Imbalance (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_smc_ess_tempering_bounds.py`](./verify_smc_ess_tempering_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=79775cc0cb4c9216602d4add78f51685be616e7e0051f91f3799e11e694a7c38`
- **Lean 4.36.0 Module:** [`lean/SmcEssTemperingBounds.lean`](./lean/SmcEssTemperingBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Cauchy-Schwarz ESS upper/lower enclosure 1 <= (sum w_i)^2 / sum w_i^2 <= N, attainment at uniform/one-hot, and tempering telescoping.

- Verified 3 exact-Q ESS Cauchy-Schwarz enclosure, tempering schedule telescoping, and symmetric information imbalance rank checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ess3_upper_identity, ess3_lower_identity, and temper_telescoping (ALL_ZERO_BAD)
