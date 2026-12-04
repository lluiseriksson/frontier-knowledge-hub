# Sweep #3058 — Reward-Tilted Noise for Generative Robot Policies: Constructive Lean 4 Universal frozen-policy preservation equivalence proving steering via observation-conditioned input-noise tilting (`m = 0` modified base weights) leaves 100% of pretrained policy weights `W` untouched (`W - m = W <-> m = 0`) (`arXiv:2612.03730`)

- **Date (UTC):** 2026-12-04T04:50:53Z
- **Original author(s):** Orin Pechler, Pedro M. P. Curvo, Abhi Gupta, Cees G. M. Snoek, Jan-Willem van de Meent, Floor Eijkelboom ([arXiv:2612.03730](https://arxiv.org/abs/2612.03730))
- **Contribution:** `contributions/2026-12-03_rtn-reward-noise-lean` (#2967)
- **Verification:** Python `0/0/0` (`bdfda2c1b3e2d692`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal frozen-policy preservation equivalence proving steering via observation-conditioned input-noise tilting (`m = 0` modified base weights) leaves 100% of pretrained policy weights `W` untouched (`W - m = W <-> m = 0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Reward-Tilted Noise Frozen Generative Robot Policy Weight-Preservation Identity) (`0/0/0`):** exact arithmetic audit (`bdfda2c1b3e2d692`).
