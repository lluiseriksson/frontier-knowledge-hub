# Preconditioning and Momentum Are All You Need for High-dimensional Linear Regression (`arXiv:2612.08755`)

- **Cycle:** `#3214` | **Contrib:** `#25469` | **Sweep:** `#28340`
- **Opportunity ID:** `OPP-2026-12-10-28245`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_preconditioned_momentum_reg.py`](./verify_preconditioned_momentum_reg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90044b810c20d6a9bc192dd700aef70ee5ee0e04152e339107e47a48abb221e1`
- **Lean 4.36.0 Module:** [`PreconditionedMomentumReg.lean`](./PreconditionedMomentumReg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies source-capacity momentum threshold nu = (2a-1)/a^2 and 1 - nu = (a-1)^2/a^2 thm:main-upper, Hessian excess risk E(w) = 3/8 eq:excess-risk, and statistical minimax lower bound 105/4096 eq:prelim-lower.

- Verified 3 exact-Q high-dimensional regression suites confirming nu/rho critical thresholds, inverse-square spectral envelope, and exact minimax sum 105/4096
- Formalized 20 Init-only Lean 4.36.0 theorems including one_minus_nu_square_identity, excess_risk_term_nonneg, and nu_numerator_pos (ALL_ZERO_BAD)
