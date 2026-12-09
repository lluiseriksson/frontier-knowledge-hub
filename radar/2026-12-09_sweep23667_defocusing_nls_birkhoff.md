# Sweep #23667 — Failure of time almost periodicity for the defocusing cubic NLS with smooth limit-periodic initial data (`arXiv:2612.10534`, Cycle #2546)

- **Date:** 2026-12-09
- **Paper:** *Failure of time almost periodicity for the defocusing cubic NLS with smooth limit-periodic initial data*, `arXiv:2612.10534` (`Integrable PDEs, Defocusing Cubic NLS & Birkhoff Coordinates (math.AP)`)
- **Contribution:** [#21436 — `contributions/2026-12-09_defocusing_nls_birkhoff/NOTE.md`](../contributions/2026-12-09_defocusing_nls_birkhoff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23572` | **Verifier SHA-256:** `821b2acf048ce9518cd2493b8c0c94de32f5e00bc42edc7ab450eb51666b9728`
- **Verification:** **CLEAN PASS** — `python -W error verify_defocusing_nls_birkhoff.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DefocusingNlsBirkhoff.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Poisson skew symmetry, defocusing NLS Hamiltonian nonnegativity, and Frechet C^k truncation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including poisson_skew_symm, quartic_modulus_nonneg, and frechet_min_cap (ALL_ZERO_BAD)
