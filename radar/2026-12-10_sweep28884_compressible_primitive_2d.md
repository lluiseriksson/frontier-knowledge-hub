# Sweep #28884 — Global strong well-posedness for large data of the 2D compressible primitive equations (`arXiv:2612.08433`, Cycle #3313)

- **Date:** 2026-12-10
- **Paper:** *Global strong well-posedness for large data of the 2D compressible primitive equations*, `arXiv:2612.08433` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25898 — `contributions/2026-12-10_compressible_primitive_2d/NOTE.md`](../contributions/2026-12-10_compressible_primitive_2d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28789` | **Verifier SHA-256:** `350fcb19e8f66fa2d1a6673590c291d45444c51c1788c168259290221ba631cb`
- **Verification:** **CLEAN PASS** — `python -W error verify_compressible_primitive_2d.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CompressiblePrimitive2d.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q fluid PDE suites confirming vertical mean/oscillation Pythagorean orthogonality 18, zero top/bottom flux cancellation, and cubic pressure monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_vertical_two, barotropic_mean_residual_zero, and pressure_cube_monotone (ALL_ZERO_BAD)
