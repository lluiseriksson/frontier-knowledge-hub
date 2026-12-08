# Sweep #20660 — A differentiable, coupled finite-strain homogenisation framework for magnetorheological elastomer composites (`arXiv:2612.11261`, Cycle #2208)

- **Date:** 2026-12-08
- **Paper:** *A differentiable, coupled finite-strain homogenisation framework for magnetorheological elastomer composites*, `arXiv:2612.11261` (`Magnetorheological Elastomer Continuum Mechanics (cs.CE)`)
- **Contribution:** [#18874 — `contributions/2026-12-08_mre_cauchy_green_deformation/NOTE.md`](../contributions/2026-12-08_mre_cauchy_green_deformation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20690` | **Verifier SHA-256:** `bebfa9144f2a118fd8398db6849254f419ce105f270d36e20bdc3e064e4fde20`
- **Verification:** **CLEAN PASS** — `python -W error verify_mre_cauchy_green_deformation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MreCauchyGreenDeformation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q deformation gradients confirming det(C) = J^2 and exact magnetic pullback duality
- Formalized 20 Init-only Lean 4.36.0 theorems including detC_eq_detF_sq, detC_pos, and c12_sq_le_diag_prod (ALL_ZERO_BAD)
