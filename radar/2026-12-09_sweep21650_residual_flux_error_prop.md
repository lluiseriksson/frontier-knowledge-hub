# Sweep #21650 — Deep FAST HI Observations of Low-Column-Density Gas across the Disk-Circumgalactic Medium Transition of NGC 3198 (`arXiv:2612.11043`, Cycle #2308)

- **Date:** 2026-12-09
- **Paper:** *Deep FAST HI Observations of Low-Column-Density Gas across the Disk-Circumgalactic Medium Transition of NGC 3198*, `arXiv:2612.11043` (`HI Circumgalactic Radio Astronomy & Error Propagation (astro-ph.GA)`)
- **Contribution:** [#19654 — `contributions/2026-12-09_residual_flux_error_prop/NOTE.md`](../contributions/2026-12-09_residual_flux_error_prop/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21680` | **Verifier SHA-256:** `f75f0d45e8d69a6d6fa6834ec24a5df3daaf5a715c55f7b237cd57642baf9753`
- **Verification:** **CLEAN PASS** — `python -W error verify_residual_flux_error_prop.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ResidualFluxErrorProp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q radio-flux uncertainty propagations across NGC 3198 residual regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including resVarNum_ge_hal_floor, resVarNum_scale_sigs, and resVarNum_mono_sigs_sum (ALL_ZERO_BAD)
