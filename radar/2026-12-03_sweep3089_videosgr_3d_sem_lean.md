# Sweep #3089 — VideoSGR: Joint Semantic-Geometric Reinforcement for 3D-Consistent Video Generation: Constructive Lean 4 Universal joint-reward dominance proving combining nonnegative semantic (`rs`) and 3D-geometric (`rg`) reinforcement scores dominates `max rs rg` and strictly improves upon semantic-only RL whenever `1 <= rg` (`arXiv:2612.03521`)

- **Date (UTC):** 2026-12-04T04:51:00Z
- **Original author(s):** Puxin Yan, Hui-Ze Tan, Tianxin Huang, Heiteur Li, Xinjie Wang, Zhizhong Su ([arXiv:2612.03521](https://arxiv.org/abs/2612.03521))
- **Contribution:** `contributions/2026-12-03_videosgr-3d-sem-lean` (#2998)
- **Verification:** Python `0/0/0` (`b369c6ab55f1fa51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal joint-reward dominance proving combining nonnegative semantic (`rs`) and 3D-geometric (`rg`) reinforcement scores dominates `max rs rg` and strictly improves upon semantic-only RL whenever `1 <= rg` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VideoSGR Joint Semantic-Geometric 3D-Consistent Video Reward Dominance) (`0/0/0`):** exact arithmetic audit (`b369c6ab55f1fa51`).
