# Spatially quasiperiodic gravity--capillary travelling waves in infinite depth (`arXiv:2612.10925`)

- **Cycle:** `#1940` | **Contrib:** `#18451` | **Sweep:** `#19947`
- **Opportunity ID:** `OPP-2026-12-08-19977`
- **Domain:** `Euler Free-Surface PDEs & KAM Diophantine Analysis (math.AP)`
- **Python Verifier (`-W error`):** [`verify_quasiperiodic_gravity_capillary_waves.py`](./verify_quasiperiodic_gravity_capillary_waves.py) — `CHECKS=1255`, `OVERALL: ALL PASS`, `CERT_SHA256=9453b47ac5dc4ae0daa4c163eb95a25dca71f55df736d441d44eb1e895112cd1`
- **Lean 4.36.0 Module:** [`lean/QuasiperiodicGravityCapillaryWaves.lean`](./lean/QuasiperiodicGravityCapillaryWaves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs exact infinite-depth spatially quasiperiodic Euler gravity-capillary waves with conformal amplitudes A=1/800, B=9/10000 and Pell-Diophantine frequencies 1, sqrt(2).

- Verified 1255 exact-Q Pell small-divisor bounds |m^2 - 2 n^2| >= 1, posterior amplitudes < 2^{-54} vs graph bounds, and Schur-complement contraction estimates
- Formalized 20 Init-only Lean 4.36.0 theorems proving pell_identity_unit_square, schurDefect_nonneg, and exact amplitude bounds (ALL_ZERO_BAD)
