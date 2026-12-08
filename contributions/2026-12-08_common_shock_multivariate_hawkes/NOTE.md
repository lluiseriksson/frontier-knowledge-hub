# Common Shock Multivariate Hawkes Processes and Multiscale Statistical Calibration (`arXiv:2612.11615`)

- **Cycle:** `#1766` | **Contrib:** `#17937` | **Sweep:** `#19328`
- **Opportunity ID:** `OPP-2026-12-08-19358`
- **Domain:** `Point Processes & Mathematical Finance (math.PR, q-fin.ST)`
- **Python Verifier (`-W error`):** [`verify_common_shock_multivariate_hawkes.py`](./verify_common_shock_multivariate_hawkes.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=fb0a717f504062568bdfeffaf063513199b96d27c5f0f3952d25766d73e51f78`
- **Lean 4.36.0 Module:** [`lean/CommonShockMultivariateHawkes.lean`](./lean/CommonShockMultivariateHawkes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Disentangles delayed exogenous Poisson common shocks from endogenous Hawkes cross-excitation via empirical covariation limits v^H + v^{CS} and closed-form delayed Epps curves.

- Verified exact 2x2 Leontief branching matrix inverses (I-K)^{-1} >= I, diagonal self-excitation decoupling, and monotone Epps triangular integrals across sampling scales
- Formalized 20 Init-only Lean 4.36.0 theorems for Leontief determinant positivity, Epps boundary matching, scale monotonicity, and variance decomposition (ALL_ZERO_BAD)
