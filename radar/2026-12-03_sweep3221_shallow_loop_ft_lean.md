# Sweep #3221 — Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models: Constructive Lean 4 Universal rollout-depth savings proving reward fine-tuning at shallow loop depth (`dTr < dDep`) strictly cuts total forward-backward loop passes across `1 <= N` rollouts (`N * dTr < N * dDep`) (`arXiv:2612.03067`)

- **Date (UTC):** 2026-12-04T04:51:24Z
- **Original author(s):** Boshi Zhang, SiYuan Ma, Yudong Gao, Yutian Zhang, Fenghua Zhang, Xiaojin Huang ([arXiv:2612.03067](https://arxiv.org/abs/2612.03067))
- **Contribution:** `contributions/2026-12-03_shallow-loop-ft-lean` (#3130)
- **Verification:** Python `0/0/0` (`97f70d218997b08b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rollout-depth savings proving reward fine-tuning at shallow loop depth (`dTr < dDep`) strictly cuts total forward-backward loop passes across `1 <= N` rollouts (`N * dTr < N * dDep`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Looped-Model Shallow-Training vs Deep-Deployment RFT Compute Savings) (`0/0/0`):** exact arithmetic audit (`97f70d218997b08b`).
