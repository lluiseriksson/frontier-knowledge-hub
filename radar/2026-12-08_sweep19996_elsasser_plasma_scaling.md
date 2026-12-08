# Sweep #19996 — Towards unification of our understanding of scaling in plasmas: the modified Iroshnikov-Kraichnan model (`arXiv:2612.11571`, Cycle #1989)

- **Date:** 2026-12-08
- **Paper:** *Towards unification of our understanding of scaling in plasmas: the modified Iroshnikov-Kraichnan model*, `arXiv:2612.11571` (`Plasma Turbulence & Magnetohydrodynamics (physics.plasm-ph)`)
- **Contribution:** [#18500 — `contributions/2026-12-08_elsasser_plasma_scaling/NOTE.md`](../contributions/2026-12-08_elsasser_plasma_scaling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20026` | **Verifier SHA-256:** `2653c2328b41f7ad69fc76b6bceedb90fdcaec8059d3c55c085d1d84a82b8795`
- **Verification:** **CLEAN PASS** — `python -W error verify_elsasser_plasma_scaling.py` -> `CHECKS=30`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ElsasserPlasmaScaling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 30 exact-Q Elsasser transformations, block-Pauli/projector algebra, diffusivity eigenvalues {nu, eta}, and propagator factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including elsasser_energy_doubled, elsasser_cross_helicity, and diffusivity_det_factor (ALL_ZERO_BAD)
