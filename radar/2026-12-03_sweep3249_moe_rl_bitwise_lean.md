# Sweep #3249 — Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning: Constructive Lean 4 Universal bitwise-diagnosis criterion proving across `L = nMatch + nDiv` MoE layers, zero BF16 train-inference divergence (`nDiv = 0`) holds IFF all `L` layers match the bitwise-exact reference (`nMatch = L`) (`arXiv:2612.02954`)

- **Date (UTC):** 2026-12-04T04:51:30Z
- **Original author(s):** Zhiyuan Zhang ([arXiv:2612.02954](https://arxiv.org/abs/2612.02954))
- **Contribution:** `contributions/2026-12-03_moe-rl-bitwise-lean` (#3158)
- **Verification:** Python `0/0/0` (`09b30acb3e72bb5c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal bitwise-diagnosis criterion proving across `L = nMatch + nDiv` MoE layers, zero BF16 train-inference divergence (`nDiv = 0`) holds IFF all `L` layers match the bitwise-exact reference (`nMatch = L`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MoE Reinforcement-Learning Bitwise-Exact Layer Agreement Equivalence) (`0/0/0`):** exact arithmetic audit (`09b30acb3e72bb5c`).
