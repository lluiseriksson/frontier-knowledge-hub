# Sweep #19947 — Spatially quasiperiodic gravity--capillary travelling waves in infinite depth (`arXiv:2612.10925`, Cycle #1940)

- **Date:** 2026-12-08
- **Paper:** *Spatially quasiperiodic gravity--capillary travelling waves in infinite depth*, `arXiv:2612.10925` (`Euler Free-Surface PDEs & KAM Diophantine Analysis (math.AP)`)
- **Contribution:** [#18451 — `contributions/2026-12-08_quasiperiodic_gravity_capillary_waves/NOTE.md`](../contributions/2026-12-08_quasiperiodic_gravity_capillary_waves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19977` | **Verifier SHA-256:** `9453b47ac5dc4ae0daa4c163eb95a25dca71f55df736d441d44eb1e895112cd1`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasiperiodic_gravity_capillary_waves.py` -> `CHECKS=1255`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasiperiodicGravityCapillaryWaves.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 1255 exact-Q Pell small-divisor bounds |m^2 - 2 n^2| >= 1, posterior amplitudes < 2^{-54} vs graph bounds, and Schur-complement contraction estimates
- Formalized 20 Init-only Lean 4.36.0 theorems proving pell_identity_unit_square, schurDefect_nonneg, and exact amplitude bounds (ALL_ZERO_BAD)
