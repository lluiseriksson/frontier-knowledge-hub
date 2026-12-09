# Sweep #22143 — Are Planets One-dimensional? Testing the Global-Mean Approximation for Primordial Magma Ocean Evolution (`arXiv:2612.10923`, Cycle #2356)

- **Date:** 2026-12-09
- **Paper:** *Are Planets One-dimensional? Testing the Global-Mean Approximation for Primordial Magma Ocean Evolution*, `arXiv:2612.10923` (`Primordial Magma Ocean Conductive Boundary Layer & Energetics (astro-ph.EP)`)
- **Contribution:** [#20092 — `contributions/2026-12-09_magma_ocean_flux_kinetic/NOTE.md`](../contributions/2026-12-09_magma_ocean_flux_kinetic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22173` | **Verifier SHA-256:** `c8e29a18f1ef80f81c216ab7601241cf34a09b085f5bec7c9df1ca39662a2fa3`
- **Verification:** **CLEAN PASS** — `python -W error verify_magma_ocean_flux_kinetic.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MagmaOceanFluxKinetic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CBL conductive feedback, mean/eddy kinetic energy, and radiative quartic difference certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including cblFluxScaled_feedback, layerKeScaled_nonneg, and radQuartic_factor (ALL_ZERO_BAD)
