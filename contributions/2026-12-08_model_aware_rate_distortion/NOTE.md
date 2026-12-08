# Model-Aware Rate-Distortion Benchmarks and Operating-Point Information Requirements for Task-Oriented Source Coding (`arXiv:2612.11365`)

- **Cycle:** `#1844` | **Contrib:** `#18355` | **Sweep:** `#19851`
- **Opportunity ID:** `OPP-2026-12-08-19881`
- **Domain:** `Information Theory & Task-Oriented Coding (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_model_aware_rate_distortion.py`](./verify_model_aware_rate_distortion.py) — `CHECKS=34`, `OVERALL: ALL PASS`, `CERT_SHA256=675012a516682df951cd4e86ac52792c45d936116cc90eb901e45b11bb401a36`
- **Lean 4.36.0 Module:** [`lean/ModelAwareRateDistortion.lean`](./lean/ModelAwareRateDistortion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives exact Gibbs operating-point channel q_U(k|U) proportional to r_U(k) 2^{lambda eta_k(W)} and m-1 active posterior contrast laws under Hamming distortion.

- Verified exact Q dyadic Gibbs operating points, unit marginal normalization, exact contrast ratios 2^{lambda(eta_k - eta_l)}, and Hamming distortion bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Gibbs weight monotonicity, transitive ratio exponents, and m-1 active contrast counts (ALL_ZERO_BAD)
