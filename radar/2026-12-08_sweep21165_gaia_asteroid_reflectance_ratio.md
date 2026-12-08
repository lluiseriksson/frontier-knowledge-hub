# Sweep #21165 — Bright stars and icy mirrors redden Gaia DR4 asteroid spectra (`arXiv:2612.11155`, Cycle #2268)

- **Date:** 2026-12-08
- **Paper:** *Bright stars and icy mirrors redden Gaia DR4 asteroid spectra*, `arXiv:2612.11155` (`Planetary Spectroscopy & Gaia DR4 Mirror Calibration (astro-ph.EP)`)
- **Contribution:** [#19204 — `contributions/2026-12-08_gaia_asteroid_reflectance_ratio/NOTE.md`](../contributions/2026-12-08_gaia_asteroid_reflectance_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21195` | **Verifier SHA-256:** `b4b832df716a7b1be0c82bea60a51a8ea3cb9ddf988d0191085e7cb5b87c1dce`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_asteroid_reflectance_ratio.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaAsteroidReflectanceRatio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaia DR4 icy-mirror transmission ratios confirming signed reddening-vs-blueing bias and neutral calibration recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including obsFluxDiff_factored, obsFluxDiff_nonneg_redden, and redSlope_add (ALL_ZERO_BAD)
