# Sweep #3122 — Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay: Constructive Lean 4 Universal ZO forward-pass savings proving one-sided estimation (`S` forward queries) cuts two-sided finite-difference query budget (`2 * S`) exactly in half (`2 * S - S = S`) (`arXiv:2612.03361`)

- **Date (UTC):** 2026-12-04T04:51:05Z
- **Original author(s):** Huanyi Xie, Liangyu Wang, Youming Tao, Xinhai Wang, Di Wang ([arXiv:2612.03361](https://arxiv.org/abs/2612.03361))
- **Contribution:** `contributions/2026-12-03_zo-moe-expert-rep-lean` (#3031)
- **Verification:** Python `0/0/0` (`67f78506bb342367`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ZO forward-pass savings proving one-sided estimation (`S` forward queries) cuts two-sided finite-difference query budget (`2 * S`) exactly in half (`2 * S - S = S`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (One-Sided Zeroth-Order MoE Fine-Tuning Exact Forward-Query Halving Identity) (`0/0/0`):** exact arithmetic audit (`67f78506bb342367`).
