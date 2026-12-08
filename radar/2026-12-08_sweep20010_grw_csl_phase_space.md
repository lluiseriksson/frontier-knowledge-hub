# Sweep #20010 — Phase-Space Analysis of the GRW and CSL Models (`arXiv:2612.11627`, Cycle #2003)

- **Date:** 2026-12-08
- **Paper:** *Phase-Space Analysis of the GRW and CSL Models*, `arXiv:2612.11627` (`Quantum Foundations & Spontaneous Collapse Models (quant-ph)`)
- **Contribution:** [#18514 — `contributions/2026-12-08_grw_csl_phase_space/NOTE.md`](../contributions/2026-12-08_grw_csl_phase_space/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20040` | **Verifier SHA-256:** `5ae7ef045393ad113428e7e7e51dca8c3d4caf546be7d4b76e9f3d21bc803fc6`
- **Verification:** **CLEAN PASS** — `python -W error verify_grw_csl_phase_space.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GrwCslPhaseSpace.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q symplectic covariance evolutions, 2x2 Wigner trace Cauchy bounds, and rational Padé GRW/CSL decoherence purity decay
- Formalized 20 Init-only Lean 4.36.0 theorems including robertson_det_sheared_invariant, shearPos_additive, and shearPos_inverse (ALL_ZERO_BAD)
