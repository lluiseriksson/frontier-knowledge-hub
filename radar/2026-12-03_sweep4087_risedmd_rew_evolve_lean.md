# Sweep #4087 — RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization: Constructive Lean 4 Universal self-evolution reward gain proving two consecutive strictly improving distillation rounds (`r0 < r1` and `r1 < r2`) accumulate total reward gain additively (`r2 - r0 = (r2 - r1) + (r1 - r0)`) (`arXiv:2612.01483`)

- **Date (UTC):** 2026-12-04T09:45:11Z
- **Original author(s):** Yixiang Zhou, An Zhao, Xuanyi Liu, Zejian Li, Yuxiang Xu, Qi Zhu ([arXiv:2612.01483](https://arxiv.org/abs/2612.01483))
- **Contribution:** `contributions/2026-12-04_risedmd-rew-evolve-lean` (#3987)
- **Verification:** Python `0/0/0` (`932034b297012b21`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal self-evolution reward gain proving two consecutive strictly improving distillation rounds (`r0 < r1` and `r1 < r2`) accumulate total reward gain additively (`r2 - r0 = (r2 - r1) + (r1 - r0)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RISE-DMD Self-Evolving Reward-Distillation Monotonicity) (`0/0/0`):** exact arithmetic audit (`932034b297012b21`).
