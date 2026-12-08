# Sweep #20024 — Waveform inaccuracy and missing physics in LISA inference of heavy, aligned-spin black hole binaries (`arXiv:2612.11696`, Cycle #2017)

- **Date:** 2026-12-08
- **Paper:** *Waveform inaccuracy and missing physics in LISA inference of heavy, aligned-spin black hole binaries*, `arXiv:2612.11696` (`Gravitational-Wave Inference & LISA TDI (gr-qc)`)
- **Contribution:** [#18528 — `contributions/2026-12-08_lisa_aligned_spin_sky_degeneracy/NOTE.md`](../contributions/2026-12-08_lisa_aligned_spin_sky_degeneracy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20054` | **Verifier SHA-256:** `8cc368fd009b291e0cca8ee83f27f12e4bc7ff2e25e6380ce113bbfee0244db`
- **Verification:** **CLEAN PASS** — `python -W error verify_lisa_aligned_spin_sky_degeneracy.py` -> `CHECKS=131`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LisaAlignedSpinSkyDegeneracy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 131 exact rational TDI Parseval identities, Pythagorean SO(2) strain invariances, 8-fold sky octant orbits, and SNR Cauchy-Schwarz bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tdi_dot_AE_zero, tdi_A_antisymm, and mode_parity_sq_unit (ALL_ZERO_BAD)
