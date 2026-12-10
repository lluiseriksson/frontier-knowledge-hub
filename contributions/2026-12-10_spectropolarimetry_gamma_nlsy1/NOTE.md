# Optical spectropolarimetry of two gamma-ray-emitting narrow-line Seyfert 1 galaxies: A probe of broad-line region geometry (`arXiv:2612.15471`)

- **Cycle:** `#3375` | **Contrib:** `#26745` | **Sweep:** `#29836`
- **Opportunity ID:** `OPP-2026-12-10-29741`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_spectropolarimetry_gamma_nlsy1.py`](./verify_spectropolarimetry_gamma_nlsy1.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9740146db0941808a6ef30df30ee97ae3fca1f3c7e2835d0315db506dd12e6ce`
- **Lean 4.36.0 Module:** [`SpectropolarimetryGammaNlsy1.lean`](./SpectropolarimetryGammaNlsy1.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact continuum-subtracted Stokes flux balance q_line * I_line + q_cont * I_cont = q_obs * I_obs (eq [3],[4]), >4-sigma broad H-alpha polarization detections in FBQS J1644+2619 & TXS 2116-077 (eq [1]), and virial M_BH ~ FWHM^2 mass shift (5385/2165)^2 (eq [6]).

- Verified 3 exact-Q spectropolarimetry suites confirming Stokes continuum-subtraction linearity, >4-sigma polarization degrees, and virial mass-broadening ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including stokes_flux_conservation, virial_fwhm_sq_broadening, and polarization_degree_nonneg (ALL_ZERO_BAD)
