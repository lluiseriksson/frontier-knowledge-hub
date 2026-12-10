# Sweep #29836 — Optical spectropolarimetry of two gamma-ray-emitting narrow-line Seyfert 1 galaxies: A probe of broad-line region geometry (`arXiv:2612.15471`, Cycle #3375)

- **Date:** 2026-12-10
- **Paper:** *Optical spectropolarimetry of two gamma-ray-emitting narrow-line Seyfert 1 galaxies: A probe of broad-line region geometry*, `arXiv:2612.15471` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#26745 — `contributions/2026-12-10_spectropolarimetry_gamma_nlsy1/NOTE.md`](../contributions/2026-12-10_spectropolarimetry_gamma_nlsy1/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29741` | **Verifier SHA-256:** `9740146db0941808a6ef30df30ee97ae3fca1f3c7e2835d0315db506dd12e6ce`
- **Verification:** **CLEAN PASS** — `python -W error verify_spectropolarimetry_gamma_nlsy1.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpectropolarimetryGammaNlsy1.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectropolarimetry suites confirming Stokes continuum-subtraction linearity, >4-sigma polarization degrees, and virial mass-broadening ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including stokes_flux_conservation, virial_fwhm_sq_broadening, and polarization_degree_nonneg (ALL_ZERO_BAD)
