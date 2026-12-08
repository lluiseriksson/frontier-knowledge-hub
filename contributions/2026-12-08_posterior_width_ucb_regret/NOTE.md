# Posterior-Width UCB: Nearly Tight Bayesian Cumulative Regret Bound via Sharp Exploration Coefficient (`arXiv:2612.11358`)

- **Cycle:** `#1851` | **Contrib:** `#18362` | **Sweep:** `#19858`
- **Opportunity ID:** `OPP-2026-12-08-19888`
- **Domain:** `Bayesian Optimization & Bandits (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_posterior_width_ucb_regret.py`](./verify_posterior_width_ucb_regret.py) — `CHECKS=131`, `OVERALL: ALL PASS`, `CERT_SHA256=153a562d42b336ae902bbca0355c43d913d54934fec61af8934decbd14d7b28b`
- **Lean 4.36.0 Module:** [`lean/PosteriorWidthUcbRegret.lean`](./lean/PosteriorWidthUcbRegret.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes normalized polynomial covering (400 p/eps)^{2d}, rank-R_0 local information gain bound C[L_T + N u(r)], and sharp posterior-width UCB simultaneous regret bounds.

- Verified exact Q rank-1 Sherman-Morrison posterior variance shrinkage, closed-form s0*lam/(t*s0+lam) tracking, local information caps, and UCB instant regret <= 2*beta*sigma
- Formalized 20 Init-only Lean 4.36.0 theorems for local information gain monotonicity, UCB-LCB band width, and Sherman-Morrison strict shrinkage (ALL_ZERO_BAD)
