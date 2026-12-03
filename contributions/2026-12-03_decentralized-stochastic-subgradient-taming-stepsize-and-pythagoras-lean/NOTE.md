# Decentralized Stochastic Subgradient Residual Taming: Constructive Lean 4 Linear-Growth Step-Size Threshold, Optimal Square Completion & Consensus Pythagoras

- **Original Paper:** Hao Wu, Chao Yin & Yuhong Dai, [arXiv:2612.01916](https://arxiv.org/abs/2612.01916)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a056f3a250ed532`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_decentralized_sg_taming.py`](src/verify_decentralized_sg_taming.py), [`lean/DecentralizedSGTaming.lean`](lean/DecentralizedSGTaming.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Wu, Chao Yin, and Yuhong Dai ([arXiv:2612.01916](https://arxiv.org/abs/2612.01916), *Full-Space Last-Iterate Convergence and Residual Taming for Decentralized Stochastic Subgradient Methods*) establish full-space last-iterate convergence for strongly convex decentralized stochastic subgradient methods when subgradients exhibit unbounded linear growth with distance from the minimizer.

## Our Verified Contribution

1. **Linear-Growth Step-Size Threshold, Optimal Square Completion & Consensus Pythagoras (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact strict-contraction threshold `2 G_1^2 eta^2 < mu eta iff 2 G_1^2 eta < mu` for `eta > 0`; (b) exact cleared square completion `8 G_1^2 (1 - mu eta + 2 G_1^2 eta^2) - (8 G_1^2 - mu^2) = (4 G_1^2 eta - mu)^2 >= 0`, certifying `eta* = mu/(4 G_1^2)` as the unique global minimizer attaining contraction `1 - mu^2/(8 G_1^2)`; and (c) exact finite-agent decentralized consensus orthogonal decomposition `sum_i (x_i - x*)^2 = sum_i (x_i - xbar)^2 + m (xbar - x*)^2` for arbitrary agent lists.
2. **Exact Step-Size & Doubly-Stochastic Gossip Contraction Audit (Python `0/0/0`):** Audits `80` `(mu, G_1, eta)` contraction checks and `21` consensus Pythagoras / doubly-stochastic gossip `(1-a)^2` variance-contraction checks.
