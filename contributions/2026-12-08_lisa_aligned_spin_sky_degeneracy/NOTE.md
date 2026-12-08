# Waveform inaccuracy and missing physics in LISA inference of heavy, aligned-spin black hole binaries (`arXiv:2612.11696`)

- **Cycle:** `#2017` | **Contrib:** `#18528` | **Sweep:** `#20024`
- **Opportunity ID:** `OPP-2026-12-08-20054`
- **Domain:** `Gravitational-Wave Inference & LISA TDI (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_lisa_aligned_spin_sky_degeneracy.py`](./verify_lisa_aligned_spin_sky_degeneracy.py) — `CHECKS=131`, `OVERALL: ALL PASS`, `CERT_SHA256=8cc368fd009b291e0cca8ee83f27f12e4bc7ff2e25e6380ce113bbfee0244db`
- **Lean 4.36.0 Module:** [`lean/LisaAlignedSpinSkyDegeneracy.lean`](./lean/LisaAlignedSpinSkyDegeneracy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies LISA TDI (A,E,T) orthogonality and Parseval conservation A^2+E^2+T^2 = X^2+Y^2+Z^2, SO(2) polarization invariance, and 8-fold Z_4 x Z_2 sky-octant group.

- Verified 131 exact rational TDI Parseval identities, Pythagorean SO(2) strain invariances, 8-fold sky octant orbits, and SNR Cauchy-Schwarz bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tdi_dot_AE_zero, tdi_A_antisymm, and mode_parity_sq_unit (ALL_ZERO_BAD)
