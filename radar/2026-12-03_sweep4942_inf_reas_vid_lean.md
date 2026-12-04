# Sweep #4942 — Does Inference-Time Reasoning Really Improve Video Understanding?: Constructive Lean 4 Universal Gain-vs-Regression Criterion proving that inference-time chain-of-thought strictly improves baseline accuracy `base < base + gain - reg` if and only if recovered questions exceed overthinking regressions `reg < gain` (for `reg <= base + gain`) (`arXiv:2612.04859`)

- **Date (UTC):** 2026-12-04T18:59:26Z
- **Original author(s):** Zhuohao Yu, Yu Zhou, Zhecan Wang, Rui Sun, Kai-Wei Chang, Nanyun Peng ([arXiv:2612.04859](https://arxiv.org/abs/2612.04859))
- **Contribution:** `contributions/2026-12-04_inf-reas-vid-lean` (#4796)
- **Verification:** Python `0/0/0` (`9b84bbecfa8967e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Gain-vs-Regression Criterion proving that inference-time chain-of-thought strictly improves baseline accuracy `base < base + gain - reg` if and only if recovered questions exceed overthinking regressions `reg < gain` (for `reg <= base + gain`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Inference-Time Video Reasoning Gain-vs-Regression Net-Delta Criterion) (`0/0/0`):** exact arithmetic audit (`9b84bbecfa8967e9`).
