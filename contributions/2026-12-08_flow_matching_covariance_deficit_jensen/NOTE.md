# Inference-Time Self-Aligned Drift for Few-Step Flow Matching (`arXiv:2612.11580`)

- **Cycle:** `#2059` | **Contrib:** `#18570` | **Sweep:** `#20066`
- **Opportunity ID:** `OPP-2026-12-08-20096`
- **Domain:** `Flow Matching Transport & Convex Concentration (cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_flow_matching_covariance_deficit_jensen.py`](./verify_flow_matching_covariance_deficit_jensen.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=bd7e9533eb086885f99e2f6951f6e85d1cfb4573975f5cb324a501e7dba12fe8`
- **Lean 4.36.0 Module:** [`lean/FlowMatchingCovarianceDeficitJensen.lean`](./lean/FlowMatchingCovarianceDeficitJensen.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conditional-mean Euler covariance deficit via two-point variance identity and quadratic Jensen gap E[phi(y)] <= E[phi(x_{t+h})].

- Verified 8 exact-Q two-point variance and Jensen covariance-deficit identities together with linear-interpolant ODE velocity exactness
- Formalized 20 Init-only Lean 4.36.0 theorems including varTwo_nonneg, jensen_deficit_nonneg, and flowOdeVel2_zero_diff (ALL_ZERO_BAD)
