# Sweep #4348 — CLUE: Correlated Latent Uncertainty for Single-Pass Deep Uncertainty Estimation: Constructive Lean 4 Universal single-pass uncertainty speedup proving evaluating one forward pass (`1 <= C`) strictly beats running any `2 <= K`-member deep ensemble or MC-dropout sample batch (`C < K * C`) (`arXiv:2612.00829`)

- **Date (UTC):** 2026-12-04T12:05:39Z
- **Original author(s):** Yucheng Wang, Wenyuan Zhao, Weifeng Zhang, Chao Tian, Xiaoning Qian ([arXiv:2612.00829](https://arxiv.org/abs/2612.00829))
- **Contribution:** `contributions/2026-12-04_clue-1pass-uncert-lean` (#4245)
- **Verification:** Python `0/0/0` (`70d24ddfbc6daf0c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal single-pass uncertainty speedup proving evaluating one forward pass (`1 <= C`) strictly beats running any `2 <= K`-member deep ensemble or MC-dropout sample batch (`C < K * C`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CLUE Single-Pass Correlated-Latent Uncertainty Compute Dominance) (`0/0/0`):** exact arithmetic audit (`70d24ddfbc6daf0c`).
