# Source Time Reversal Method in Elasticity with Regularization by Mollifiers (`arXiv:2612.11581`)

- **Cycle:** `#1778` | **Contrib:** `#17949` | **Sweep:** `#19340`
- **Opportunity ID:** `OPP-2026-12-08-19370`
- **Domain:** `Numerical Analysis & Elasticity Inverse Problems (math.NA, math.AP)`
- **Python Verifier (`-W error`):** [`verify_source_time_reversal_elasticity.py`](./verify_source_time_reversal_elasticity.py) — `CHECKS=78`, `OVERALL: ALL PASS`, `CERT_SHA256=420ac5e8098b91fd79b3f554e96f668fe0c51625f8b6bcf98bf418b75ff023c1`
- **Lean 4.36.0 Module:** [`lean/SourceTimeReversalElasticity.lean`](./lean/SourceTimeReversalElasticity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves well-posedness and strong convexity c_beta > 0 of Gaussian-mollifier regularized elasticity time reversal via exact Fourier denominator lower bounds d_beta(omega) >= c_beta > 0.

- Verified exact Fourier regularization denominator lower bounds d_beta(omega) >= min(gamma_0^2/4, (1 - phi_hat(omega_0))^2), filter stability, and Lame wave-speed gaps c_P^2 > c_S^2
- Formalized 20 Init-only Lean 4.36.0 theorems for denominator coercivity under spectral dichotomy, Lame wave-speed separation, and regularization monotonicity (ALL_ZERO_BAD)
