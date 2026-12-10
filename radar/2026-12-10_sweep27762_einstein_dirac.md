# Sweep #27762 — Nonlinear Stability of Self-Gravitating Massive Dirac Fields in the Near-Minkowski Regime (`arXiv:2612.09084`, Cycle #3081)

- **Date:** 2026-12-10
- **Paper:** *Nonlinear Stability of Self-Gravitating Massive Dirac Fields in the Near-Minkowski Regime*, `arXiv:2612.09084` (`General Relativity & Analysis of PDEs (gr-qc; math.AP)`)
- **Contribution:** [#24971 — `contributions/2026-12-10_einstein_dirac/NOTE.md`](../contributions/2026-12-10_einstein_dirac/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27667` | **Verifier SHA-256:** `c7dce55b384681dec222c95f491731c6976ba26b1ef26e2ff36f6661a05ec68b`
- **Verification:** **CLEAN PASS** — `python -W error verify_einstein_dirac.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EinsteinDiracStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q relativity suites confirming Minkowski trace-reversal tr(G) = -R, real symmetric Dirac stress tensor component, and metric decay bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including einstein_trace_identity_4d, hyperboloidal_radii_diff_sq, and causality_cone_ratio_bound (ALL_ZERO_BAD)
