# Subpopulation Treatment Effect Pattern Plot (STEPP): A Computationally Efficient Bayesian Approach for Binary Outcomes (`arXiv:2612.10146`)

- **Cycle:** `#2676` | **Contrib:** `#21911` | **Sweep:** `#24242`
- **Opportunity ID:** `OPP-2026-12-09-24147`
- **Domain:** `Biostatistics Methodology, Bayesian STEPP Subpopulation Plots (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_bayesian_stepp_binary.py`](./verify_bayesian_stepp_binary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=925d944f1267eebf546c21878f6da0a1a1cb0b1f3348e0b76e621f8cd783308e`
- **Lean 4.36.0 Module:** [`lean/BayesianSteppBinary.lean`](./lean/BayesianSteppBinary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Beta(lam+y, lam+n-y) conjugate posterior means, STEPP window overlap r1/r2 = 1 - 1/L, and centered difference T_j = Delta_j - Delta_ALL.

- Verified 3 exact-Q conjugate Beta posterior means (Jeffreys & Laplace priors), window overlap ratios 1 - 1/L, and convex treatment contrasts
- Formalized 20 Init-only Lean 4.36.0 theorems including beta_mean_bounded_zero_one, stepp_reconstruction_linearity, and centered_stat_shift_invariant (ALL_ZERO_BAD)
