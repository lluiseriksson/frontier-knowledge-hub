# Sweep #29894 — Ultramassive white dwarf models for asteroseismology (`arXiv:2612.15407`, Cycle #3433)

- **Date:** 2026-12-11
- **Paper:** *Ultramassive white dwarf models for asteroseismology*, `arXiv:2612.15407` (`Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#26803 — `contributions/2026-12-11_umwd_asteroseismology_models/NOTE.md`](../contributions/2026-12-11_umwd_asteroseismology_models/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29799` | **Verifier SHA-256:** `540ed651c51e1717a04828ffcdf0f28fd0f43760174e1035c4b787f01712e4e7`
- **Verification:** **CLEAN PASS** — `python -W error verify_umwd_asteroseismology_models.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UmdwAsteroseismologyModels.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q white-dwarf asteroseismology suites confirming g-mode spacing ratios, Ledoux buoyancy stabilization, and ONe vs CO Z^5 crystallization gap
- Formalized 20 Init-only Lean 4.36.0 theorems including ledoux_stabilizes_convection, gmode_spacing_decreases_with_ell, and asymptotic_gmode_dipole_quadrupole_sq (ALL_ZERO_BAD)
