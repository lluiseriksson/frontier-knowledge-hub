# Sweep #28314 — A Landsberg metric on the two-torus that is not Berwald (`arXiv:2612.08835`, Cycle #3188)

- **Date:** 2026-12-10
- **Paper:** *A Landsberg metric on the two-torus that is not Berwald*, `arXiv:2612.08835` (`Differential Geometry (math.DG)`)
- **Contribution:** [#25443 — `contributions/2026-12-10_torus_nonberwald_landsberg/NOTE.md`](../contributions/2026-12-10_torus_nonberwald_landsberg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28219` | **Verifier SHA-256:** `1d00ebfed2b953d5d12cce3f943c40ec7c96e908f77fdd7f1b77a0c9022d481a`
- **Verification:** **CLEAN PASS** — `python -W error verify_torus_nonberwald_landsberg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TorusNonberwaldLandsberg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Finsler/Lienard differential-geometric suites confirming odd dissipation cancellation and Berwald-vs-Landsberg tensor identities
- Formalized 20 Init-only Lean 4.36.0 theorems including lienard_energy_derivative, odd_damping_cancellation, and polar_arg_harmonic_neg_one (ALL_ZERO_BAD)
