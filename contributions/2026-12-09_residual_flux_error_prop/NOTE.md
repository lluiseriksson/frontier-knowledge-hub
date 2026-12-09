# Deep FAST HI Observations of Low-Column-Density Gas across the Disk-Circumgalactic Medium Transition of NGC 3198 (`arXiv:2612.11043`)

- **Cycle:** `#2308` | **Contrib:** `#19654` | **Sweep:** `#21650`
- **Opportunity ID:** `OPP-2026-12-09-21680`
- **Domain:** `HI Circumgalactic Radio Astronomy & Error Propagation (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_residual_flux_error_prop.py`](./verify_residual_flux_error_prop.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f75f0d45e8d69a6d6fa6834ec24a5df3daaf5a715c55f7b237cd57642baf9753`
- **Lean 4.36.0 Module:** [`lean/ResidualFluxErrorProp.lean`](./lean/ResidualFluxErrorProp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies HI residual fraction uncertainty propagation F_Tot^4 * sigma_res^2 = (F_Hal * sigma_Tot)^2 + (F_Tot * sigma_Hal)^2 >= (F_Tot * sigma_Hal)^2.

- Verified 3 exact-Q radio-flux uncertainty propagations across NGC 3198 residual regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including resVarNum_ge_hal_floor, resVarNum_scale_sigs, and resVarNum_mono_sigs_sum (ALL_ZERO_BAD)
