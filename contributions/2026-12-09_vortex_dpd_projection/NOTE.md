# VORTEX: VLSI Architectures for Efficient FPGA Realization of Optimized DPD Recurrent Units (`arXiv:2612.10835`)

- **Cycle:** `#2397` | **Contrib:** `#20523` | **Sweep:** `#22629`
- **Opportunity ID:** `OPP-2026-12-09-22219`
- **Domain:** `Digital Predistortion Recurrent Projection & Signal Processing (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_vortex_dpd_projection.py`](./verify_vortex_dpd_projection.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=23b9000d29f29f6812c52189f127b8b2500e9b0b5e1156b63e559354d4b8c15d`
- **Lean 4.36.0 Module:** [`lean/VortexDpdProjection.lean`](./lean/VortexDpdProjection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear-gain DPD projection G = <y,x>/<x,x> Pythagorean residual energy and quadratic gain sensitivity.

- Verified 3 exact-Q optimal gain normal-equation orthogonality, DPD fixed-point MSE=0, and PA fit norm-squared checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dpdErr2_exact_gain, normSq2_scale, and gainDiffSq_mono_xx (ALL_ZERO_BAD)
