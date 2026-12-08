# Sweep #20585 — ACUC-FM: Anchored Contextual Utility-Calibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction (`arXiv:2612.11458`, Cycle #2133)

- **Date:** 2026-12-08
- **Paper:** *ACUC-FM: Anchored Contextual Utility-Calibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction*, `arXiv:2612.11458` (`Conditional Flow Matching & Trajectory Prediction (cs.AI)`)
- **Contribution:** [#18799 — `contributions/2026-12-08_flow_matching_linear_path_invariance/NOTE.md`](../contributions/2026-12-08_flow_matching_linear_path_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20615` | **Verifier SHA-256:** `881adc07abb05214d3dfba0e0a7c0e9a5016cbe338fb7d6fd2f6e775ad799078`
- **Verification:** **CLEAN PASS** — `python -W error verify_flow_matching_linear_path_invariance.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FlowMatchingLinearPathInvariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q Q^3 conditional flow interpolation evaluations confirming endpoint matching and path increment invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including zTau_step_diff, zTau_lower, and fmLoss2_even_err (ALL_ZERO_BAD)
