# High-Dimensional Moderate Deviations and Gaussian Bootstrap Over Rectangles (`arXiv:2612.11551`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of replication root bounds and sub-Weibull error exponents (arXiv:2612.11551):

- Exact algebraic verification of Lemma `lem:root` (`|(1-s)^k - (1-p)^k| <= eps <= 1/8 => |s/p - 1| <= 16 eps`) and elementary geometric-sum bounds without calculus.
- Exact sub-Weibull exponent identities `1 + 2/gamma = 2*(1/2 + 1/gamma)` for `gamma >= 1` and survival monotonicity inequalities.

## Files
- `verify_high_dim_moderate_deviations_bootstrap.py` — pure-stdlib zero-float rational replication verifier.
- `lean/HighDimModerateDeviationsBootstrap.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
