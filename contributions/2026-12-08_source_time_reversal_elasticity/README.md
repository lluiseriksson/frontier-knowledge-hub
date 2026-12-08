# Source Time Reversal Method in Elasticity with Regularization by Mollifiers (`arXiv:2612.11581`)

Pure-stdlib exact rational spectral-symbol verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of mollifier-regularized elasticity time reversal (arXiv:2612.11581):

- Exact denominator coercivity bound `d_beta(omega) = |g_hat(omega)|^2 + |1 - phi_beta(omega)|^2 >= c_beta > 0`.
- Lamé wave-speed separation `c_P^2 - c_S^2 = (lambda + mu)/rho > 0`, strong convexity inequalities, and spectral lower bounds.

## Files
- `verify_source_time_reversal_elasticity.py` — pure-stdlib zero-float spectral & Lamé verifier.
- `lean/SourceTimeReversalElasticity.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
