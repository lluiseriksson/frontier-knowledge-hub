# Sweep #20066 — Inference-Time Self-Aligned Drift for Few-Step Flow Matching (`arXiv:2612.11580`, Cycle #2059)

- **Date:** 2026-12-08
- **Paper:** *Inference-Time Self-Aligned Drift for Few-Step Flow Matching*, `arXiv:2612.11580` (`Flow Matching Transport & Convex Concentration (cs.LG, stat.ML)`)
- **Contribution:** [#18570 — `contributions/2026-12-08_flow_matching_covariance_deficit_jensen/NOTE.md`](../contributions/2026-12-08_flow_matching_covariance_deficit_jensen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20096` | **Verifier SHA-256:** `bd7e9533eb086885f99e2f6951f6e85d1cfb4573975f5cb324a501e7dba12fe8`
- **Verification:** **CLEAN PASS** — `python -W error verify_flow_matching_covariance_deficit_jensen.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FlowMatchingCovarianceDeficitJensen.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q two-point variance and Jensen covariance-deficit identities together with linear-interpolant ODE velocity exactness
- Formalized 20 Init-only Lean 4.36.0 theorems including varTwo_nonneg, jensen_deficit_nonneg, and flowOdeVel2_zero_diff (ALL_ZERO_BAD)
