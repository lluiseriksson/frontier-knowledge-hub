# Sweep #4150 — Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure: Constructive Lean 4 Universal metric loop-closure criterion proving a closed three-leg UWB trajectory `(d1, d2, d3)` has zero net displacement (`d1 + d2 + d3 = 0`) if and only if the return leg equals the exact negative sum of the outbound legs (`d3 = -(d1 + d2)`) (`arXiv:2612.01307`)

- **Date (UTC):** 2026-12-04T09:45:24Z
- **Original author(s):** Thomas Vreys, Anton Lambrecht, Adelina Giurea, Jono Vanhie-Van Gerwen, Jeroen Hoebeke, Eli De Poorter ([arXiv:2612.01307](https://arxiv.org/abs/2612.01307))
- **Contribution:** `contributions/2026-12-04_uwb-radar-loop-slam-lean` (#4050)
- **Verification:** Python `0/0/0` (`f77672ee339c85b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal metric loop-closure criterion proving a closed three-leg UWB trajectory `(d1, d2, d3)` has zero net displacement (`d1 + d2 + d3 = 0`) if and only if the return leg equals the exact negative sum of the outbound legs (`d3 = -(d1 + d2)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Anchorless UWB-Radar SLAM Metric Loop-Closure Conservation) (`0/0/0`):** exact arithmetic audit (`f77672ee339c85b6`).
