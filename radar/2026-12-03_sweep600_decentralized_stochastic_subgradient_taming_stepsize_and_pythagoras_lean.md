# Sweep #600 — Decentralized Stochastic Subgradient Residual Taming: Constructive Lean 4 Linear-Growth Step-Size Threshold, Optimal Square Completion & Consensus Pythagoras (`arXiv:2612.01916`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Hao Wu, Chao Yin & Yuhong Dai ([arXiv:2612.01916](https://arxiv.org/abs/2612.01916))
- **Contribution:** `contributions/2026-12-03_decentralized-stochastic-subgradient-taming-stepsize-and-pythagoras-lean` (#584)
- **Verification:** Python `0/0/0` (`1a056f3a250ed532`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Linear-Growth Step-Size Contraction & Consensus Pythagoras (Lean 4 `3/3`, `0 Classical.choice`):** proves `eta < mu/(2 G_1^2)` iff strict contraction, unique optimum `eta* = mu/(4 G_1^2)` via exact square completion, and finite-agent consensus Pythagoras.
  - **Exact Step-Size & Gossip Audit (`0/0/0`):** verifies 80 contraction points and 21 doubly-stochastic gossip variance contractions.
