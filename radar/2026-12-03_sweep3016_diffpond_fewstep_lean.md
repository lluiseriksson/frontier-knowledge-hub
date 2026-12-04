# Sweep #3016 — DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models: Constructive Lean 4 Universal rollout-acceleration identity proving online RL on a `tf`-step generator (`tf <= t_full`) across `R` rollouts saves exact `R * (t_full - tf)` denoising function evaluations (`arXiv:2612.03900`)

- **Date (UTC):** 2026-12-04T04:50:46Z
- **Original author(s):** Zhenglin Cheng, Peng Sun, Jun Xie, Jiacheng Liu, Jiaming Liu, Jiaqi Wang ([arXiv:2612.03900](https://arxiv.org/abs/2612.03900))
- **Contribution:** `contributions/2026-12-03_diffpond-fewstep-lean` (#2925)
- **Verification:** Python `0/0/0` (`bc879b9a18d30ded`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rollout-acceleration identity proving online RL on a `tf`-step generator (`tf <= t_full`) across `R` rollouts saves exact `R * (t_full - tf)` denoising function evaluations (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DiffusionPOND Few-Step Online-RL Denoising-Rollout Cost Savings) (`0/0/0`):** exact arithmetic audit (`bc879b9a18d30ded`).
