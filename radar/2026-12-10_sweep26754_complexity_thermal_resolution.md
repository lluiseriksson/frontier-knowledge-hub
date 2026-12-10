# Sweep #26754 — Rise and fall of complexity at thermal resolution (`arXiv:2612.09425`, Cycle #2963)

- **Date:** 2026-12-10
- **Paper:** *Rise and fall of complexity at thermal resolution*, `arXiv:2612.09425` (`Statistical Mechanics & Rate-Distortion Theory (cond-mat.stat-mech)`)
- **Contribution:** [#24108 — `contributions/2026-12-10_complexity_thermal_resolution/NOTE.md`](../contributions/2026-12-10_complexity_thermal_resolution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26659` | **Verifier SHA-256:** `d3b99ecf0d7f43aede574f5e8257da794e8c8ac1a04295d1a12c0565c07da42a`
- **Verification:** **CLEAN PASS** — `python -W error verify_complexity_thermal_res.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ComplexityThermalResolution.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering rational reverse waterfilling levels, thermal distortion sums, and multi-mode complexity scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including min_monotone_waterlevel, weighted_distortion_nonneg_two, and entropy_complexity_slack (ALL_ZERO_BAD)
