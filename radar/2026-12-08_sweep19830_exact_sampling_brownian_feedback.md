# Sweep #19830 — Exact Sampling Thresholds for a Scalar Linear System with Brownian Feedback Based on Discrete Observations (`arXiv:2612.11448`, Cycle #1823)

- **Date:** 2026-12-08
- **Paper:** *Exact Sampling Thresholds for a Scalar Linear System with Brownian Feedback Based on Discrete Observations*, `arXiv:2612.11448` (`Stochastic Control & Special Functions (math.OC, math.PR)`)
- **Contribution:** [#18334 — `contributions/2026-12-08_exact_sampling_brownian_feedback/NOTE.md`](../contributions/2026-12-08_exact_sampling_brownian_feedback/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19860` | **Verifier SHA-256:** `92f73d60682591aa22fc4c3696848be9b171195e02915472c36112018ddcc48d`
- **Verification:** **CLEAN PASS** — `python -W error verify_exact_sampling_brownian_feedback.py` -> `CHECKS=97`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExactSamplingBrownianFeedback.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q[xi] truncated through degree 12 for Kummer ODE, derivative shift formula, and Kummer transformation M(a;c;xi) = e^{xi} M(c-a;c;-xi)
- Formalized 20 Init-only Lean 4.36.0 theorems for Kummer shift monotonicity, positive parameter ratios, and ODE step nondegeneracy (ALL_ZERO_BAD)
