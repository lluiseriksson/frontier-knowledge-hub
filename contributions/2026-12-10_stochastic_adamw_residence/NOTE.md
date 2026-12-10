# Residence and Escape in Stochastic AdamW (`arXiv:2612.09576`)

- **Cycle:** `#2895` | **Contrib:** `#23660` | **Sweep:** `#26241`
- **Opportunity ID:** `OPP-2026-12-10-26146`
- **Domain:** `Machine Learning & Stochastic Optimization (cs.LG / math.OC)`
- **Python Verifier (`-W error`):** [`verify_adamw_residence.py`](./verify_adamw_residence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6f696c3e1a61e5f66d0d8d5e47559e1df2914d4d07485a3f73f0a5d2d1ce1d29`
- **Lean 4.36.0 Module:** [`StochasticAdamWResidence.lean`](./StochasticAdamWResidence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies AdamW second-moment variance domination S_i(x) >= (d_i F)^2, discrete bias-correction factor recurrence A_{n+1} - A_n = h_{n+1}*a_{n+1}*(1 - A_n), and quadratic noise-norm remainder bounds.

- Verified 3 exact-Q suites covering mini-batch second-moment decomposition, bias-correction [0,1] monotonicity, and p=2 noise-norm remainder bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including two_point_second_moment_variance, discrete_correction_step_identity, and noise_norm_p2_majorized (ALL_ZERO_BAD)
