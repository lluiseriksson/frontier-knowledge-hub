# High-Contrast Thermoelastic Resonances (`arXiv:2612.17183`)

- **Cycle:** `#3571` | **Contrib:** `#27686` | **Sweep:** `#30922`
- **Opportunity ID:** `OPP-2026-12-11-30382`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_high_contrast_thermoelastic_resonances.py`](./verify_high_contrast_thermoelastic_resonances.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=72708dcbdb4fc4b8470e8f88a6082aaf0bef341329ea322222027cf9bd2abc2b`
- **Lean 4.36.0 Module:** [`HighContrastThermoelasticResonances.lean`](./HighContrastThermoelasticResonances.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies high-contrast Biot thermoelastic inclusion scattering (c:setup-modal, c:setup-factorization, c:setup-coefficients): exact coupled wavenumber polynomial identity, Onsager symmetry lam0*eta = T0*gamma, and tau^1 < tau^{3/4} < tau^{1/2} width hierarchy.

- Verified 3 exact-Q thermoelastic-PDE suites confirming Biot Helmholtz modal factorization, 2D/3D bulk-modulus positivity, and tau -> 0 width ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including biot_operator_factorization_identity, onsager_coupling_identity, and bulk_modulus_pos_3d (ALL_ZERO_BAD)
