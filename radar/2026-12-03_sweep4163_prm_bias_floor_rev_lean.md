# Sweep #4163 — The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals: Constructive Lean 4 Universal PRM-reversal witness proving whenever a suboptimal policy's upward process-reward bias exceeds the true value gap (`rGood - rBad < b` with `rBad < rGood`), the biased PRM strictly reverses policy preference (`rGood < rBad + b`) (`arXiv:2612.01277`)

- **Date (UTC):** 2026-12-04T09:45:28Z
- **Original author(s):** Yunhe Li, Yuke Wang, Mengzhe Ruan, Hao Shi, Congliang Chen, Linqi Song ([arXiv:2612.01277](https://arxiv.org/abs/2612.01277))
- **Contribution:** `contributions/2026-12-04_prm-bias-floor-rev-lean` (#4063)
- **Verification:** Python `0/0/0` (`6e7ea0e7ce53dde8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal PRM-reversal witness proving whenever a suboptimal policy's upward process-reward bias exceeds the true value gap (`rGood - rBad < b` with `rBad < rGood`), the biased PRM strictly reverses policy preference (`rGood < rBad + b`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Imperfect Process-Reward Model Finite-Budget Ranking-Reversal Criterion) (`0/0/0`):** exact arithmetic audit (`6e7ea0e7ce53dde8`).
