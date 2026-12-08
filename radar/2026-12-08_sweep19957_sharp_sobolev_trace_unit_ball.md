# Sweep #19957 — A sharp Sobolev trace inequality in the unit ball (`arXiv:2612.10882`, Cycle #1950)

- **Date:** 2026-12-08
- **Paper:** *A sharp Sobolev trace inequality in the unit ball*, `arXiv:2612.10882` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#18461 — `contributions/2026-12-08_sharp_sobolev_trace_unit_ball/NOTE.md`](../contributions/2026-12-08_sharp_sobolev_trace_unit_ball/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19987` | **Verifier SHA-256:** `2198f17b430ff9695c92c6b9a173f6e113dc6bd71f2c8c8bdaf1fff84afc48d4`
- **Verification:** **CLEAN PASS** — `python -W error verify_sharp_sobolev_trace_unit_ball.py` -> `CHECKS=28`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SharpSobolevTraceUnitBall.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 28 exact-Q DN harmonic Green/Poisson kernel contractions, convex polarization drops, and boundary moment identities
- Formalized 20 Init-only Lean 4.36.0 theorems including dn_eigenvalue_spectral_gap, absInt_mul_nonneg_bound, and critical_sobolev_bounds (ALL_ZERO_BAD)
