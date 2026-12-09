# Are Planets One-dimensional? Testing the Global-Mean Approximation for Primordial Magma Ocean Evolution (`arXiv:2612.10923`)

- **Cycle:** `#2356` | **Contrib:** `#20092` | **Sweep:** `#22143`
- **Opportunity ID:** `OPP-2026-12-09-22173`
- **Domain:** `Primordial Magma Ocean Conductive Boundary Layer & Energetics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_magma_ocean_flux_kinetic.py`](./verify_magma_ocean_flux_kinetic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c8e29a18f1ef80f81c216ab7601241cf34a09b085f5bec7c9df1ca39662a2fa3`
- **Lean 4.36.0 Module:** [`lean/MagmaOceanFluxKinetic.lean`](./lean/MagmaOceanFluxKinetic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies magma-ocean CBL conductive flux feedback Delta F = -G_m Delta T_s, atmospheric kinetic/eddy KE nonnegativity, and radiative quartic T_s^4 - T_b^4 factorization.

- Verified 3 exact-Q CBL conductive feedback, mean/eddy kinetic energy, and radiative quartic difference certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including cblFluxScaled_feedback, layerKeScaled_nonneg, and radQuartic_factor (ALL_ZERO_BAD)
