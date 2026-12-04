# Sweep #4956 — Continual Imitation Learning in World Action Models: Understanding Forgetting Across Modules: Constructive Lean 4 Universal Modular-Forgetting Contraction proving that freezing or regularizing the world-model module (`fWm' <= fWm`) while holding encoder `fVis` and action-head `fAct` forgetting fixed monotonically reduces total WAM forgetting `fVis + fWm' + fAct <= fVis + fWm + fAct` (`arXiv:2612.04886`)

- **Date (UTC):** 2026-12-04T18:59:30Z
- **Original author(s):** Tianqi Wang, Yang Chen, Jie Zhang, Li Shen, Dongjie Wang, Chuan Guo, Jingcai Guo ([arXiv:2612.04886](https://arxiv.org/abs/2612.04886))
- **Contribution:** `contributions/2026-12-04_cil-wam-forget-lean` (#4810)
- **Verification:** Python `0/0/0` (`ea24c3220bfd2c0e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Modular-Forgetting Contraction proving that freezing or regularizing the world-model module (`fWm' <= fWm`) while holding encoder `fVis` and action-head `fAct` forgetting fixed monotonically reduces total WAM forgetting `fVis + fWm' + fAct <= fVis + fWm + fAct` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Continual Imitation Learning World-Action-Model Modular Forgetting Bound) (`0/0/0`):** exact arithmetic audit (`ea24c3220bfd2c0e`).
