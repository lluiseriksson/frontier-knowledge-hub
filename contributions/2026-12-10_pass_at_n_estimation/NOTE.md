# Statistical Limits and Adaptive Estimation of pass@N (`arXiv:2612.08876`)

- **Cycle:** `#3170` | **Contrib:** `#25425` | **Sweep:** `#28296`
- **Opportunity ID:** `OPP-2026-12-10-28201`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_pass_at_n_estimation.py`](./verify_pass_at_n_estimation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=64e0c5706755ad5ed093c7b273647294dbce0b58550bc872707e3ad80d858d38`
- **Lean 4.36.0 Module:** [`PassAtNEstimation.lean`](./PassAtNEstimation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unbiased Bernstein-basis pass@N estimator for B=4 N=2 eq:count/eq:target, exact identification width 2*E_1((1-p)^2) = 1/4 thm:duality/eq:duality, and population vs fixed variance split eq:lower.

- Verified 3 exact-Q pass@N suites confirming Bernstein unbiased coefficients [1, 1/2, 1/6, 0, 0], Chebyshev equioscillation attainment gap 1/4, and law of total variance excess
- Formalized 20 Init-only Lean 4.36.0 theorems including chebyshev_error_scale_eight, failure_prob_complement, and unit_prob_in_interval (ALL_ZERO_BAD)
