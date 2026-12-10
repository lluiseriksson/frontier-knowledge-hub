# Sweep #26734 — Exponential stability of three-dimensional compressible nematic flows in bounded domains (`arXiv:2612.09465`, Cycle #2943)

- **Date:** 2026-12-10
- **Paper:** *Exponential stability of three-dimensional compressible nematic flows in bounded domains*, `arXiv:2612.09465` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#24088 — `contributions/2026-12-10_compressible_nematic_stability/NOTE.md`](../contributions/2026-12-10_compressible_nematic_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26639` | **Verifier SHA-256:** `c46505980383895f999e4b5ded619d57771aaa358dd5b032d11c107dc1650a6a`
- **Verification:** **CLEAN PASS** — `python -W error verify_nematic_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CompressibleNematicStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q vector calculus suites covering harmonic-map tension orthogonality, director transport energy balance, and Lame viscosity positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including tension_split_pythagorean_identity, lame_stokes_pos, and dissipation_pointwise_nonneg (ALL_ZERO_BAD)
