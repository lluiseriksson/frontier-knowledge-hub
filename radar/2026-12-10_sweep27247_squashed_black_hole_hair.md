# Sweep #27247 — Squashed Black Hole with Scalar Hair in Scalar-Tensor Gravity (`arXiv:2612.09307`, Cycle #3011)

- **Date:** 2026-12-10
- **Paper:** *Squashed Black Hole with Scalar Hair in Scalar-Tensor Gravity*, `arXiv:2612.09307` (`General Relativity & Quantum Cosmology (gr-qc; hep-th)`)
- **Contribution:** [#24526 — `contributions/2026-12-10_squashed_black_hole_hair/NOTE.md`](../contributions/2026-12-10_squashed_black_hole_hair/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27152` | **Verifier SHA-256:** `a713b2e45fa4e85166458b9ef1702f8224cc4c929ce864ce7a34d0fb471c8c5c`
- **Verification:** **CLEAN PASS** — `python -W error verify_squashed_bh_hair.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SquashedBlackHoleHair.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 4D stress-energy trace evaluation, positive-definite sigma-model quadratic forms, and GR coupling scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including stress_trace_4d_cleared, four_d_trace_simplify, and sigma_model_metric_psd (ALL_ZERO_BAD)
