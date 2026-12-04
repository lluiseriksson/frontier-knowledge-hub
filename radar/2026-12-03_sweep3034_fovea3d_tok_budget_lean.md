# Sweep #3034 — Where to spend scene tokens in 3D large multimodal models: Constructive Lean 4 Universal fixed-budget token reallocation identity proving that under constant 3D scene-token cap `B`, reallocating `f1 <= f2 <= B` tokens to the instruction-relevant foveal region shifts exact `f2 - f1` tokens from peripheral context (`(B - f1) - (B - f2) = f2 - f1`) (`arXiv:2612.03825`)

- **Date (UTC):** 2026-12-04T04:50:50Z
- **Original author(s):** Guofeng Mei, Qinfeng Xiao, Wentao Qu, Zanxi Ruan, Chenhan Jiang, Bo Yang ([arXiv:2612.03825](https://arxiv.org/abs/2612.03825))
- **Contribution:** `contributions/2026-12-03_fovea3d-tok-budget-lean` (#2943)
- **Verification:** Python `0/0/0` (`646fc0d38dd710c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal fixed-budget token reallocation identity proving that under constant 3D scene-token cap `B`, reallocating `f1 <= f2 <= B` tokens to the instruction-relevant foveal region shifts exact `f2 - f1` tokens from peripheral context (`(B - f1) - (B - f2) = f2 - f1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fovea3D Instruction-Conditioned 3D Scene-Token Budget Conservation) (`0/0/0`):** exact arithmetic audit (`646fc0d38dd710c8`).
