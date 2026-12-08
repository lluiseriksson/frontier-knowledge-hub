# Exact Sampling Thresholds for a Scalar Linear System with Brownian Feedback Based on Discrete Observations (`arXiv:2612.11448`)

- **Cycle:** `#1823` | **Contrib:** `#18334` | **Sweep:** `#19830`
- **Opportunity ID:** `OPP-2026-12-08-19860`
- **Domain:** `Stochastic Control & Special Functions (math.OC, math.PR)`
- **Python Verifier (`-W error`):** [`verify_exact_sampling_brownian_feedback.py`](./verify_exact_sampling_brownian_feedback.py) — `CHECKS=97`, `OVERALL: ALL PASS`, `CERT_SHA256=92f73d60682591aa22fc4c3696848be9b171195e02915472c36112018ddcc48d`
- **Lean 4.36.0 Module:** [`lean/ExactSamplingBrownianFeedback.lean`](./lean/ExactSamplingBrownianFeedback.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Kummer confluent hypergeometric formulas M(a;c;xi) for Gaussian fractional moments, shift derivatives (a/c) M(a+1;c+1;xi), and sampling maximal bounds.

- Verified exact Q[xi] truncated through degree 12 for Kummer ODE, derivative shift formula, and Kummer transformation M(a;c;xi) = e^{xi} M(c-a;c;-xi)
- Formalized 20 Init-only Lean 4.36.0 theorems for Kummer shift monotonicity, positive parameter ratios, and ODE step nondegeneracy (ALL_ZERO_BAD)
