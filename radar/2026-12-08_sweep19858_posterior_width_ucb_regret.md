# Sweep #19858 — Posterior-Width UCB: Nearly Tight Bayesian Cumulative Regret Bound via Sharp Exploration Coefficient (`arXiv:2612.11358`, Cycle #1851)

- **Date:** 2026-12-08
- **Paper:** *Posterior-Width UCB: Nearly Tight Bayesian Cumulative Regret Bound via Sharp Exploration Coefficient*, `arXiv:2612.11358` (`Bayesian Optimization & Bandits (stat.ML)`)
- **Contribution:** [#18362 — `contributions/2026-12-08_posterior_width_ucb_regret/NOTE.md`](../contributions/2026-12-08_posterior_width_ucb_regret/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19888` | **Verifier SHA-256:** `153a562d42b336ae902bbca0355c43d913d54934fec61af8934decbd14d7b28b`
- **Verification:** **CLEAN PASS** — `python -W error verify_posterior_width_ucb_regret.py` -> `CHECKS=131`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PosteriorWidthUcbRegret.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q rank-1 Sherman-Morrison posterior variance shrinkage, closed-form s0*lam/(t*s0+lam) tracking, local information caps, and UCB instant regret <= 2*beta*sigma
- Formalized 20 Init-only Lean 4.36.0 theorems for local information gain monotonicity, UCB-LCB band width, and Sherman-Morrison strict shrinkage (ALL_ZERO_BAD)
