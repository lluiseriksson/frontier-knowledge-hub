# Sweep #5080 — JPT-Pruner: Joint Patch-Token Pruning for Vision-Language-Action Models: Constructive Lean 4 Universal Joint-Pruning Quadratic Savings proving pruning `nPrune >= 1` visual-patch and language tokens (`nKeep + nPrune = nFull`) strictly lowers quadratic self-attention cost `nKeep * nKeep < nFull * nFull` (`arXiv:2612.05108`)

- **Date (UTC):** 2026-12-04T19:00:14Z
- **Original author(s):** Zhengxin Li, Chongzhen Tian, Hui Yuan, Longyue Qian, Tao Zhou, Jinglin Zhang ([arXiv:2612.05108](https://arxiv.org/abs/2612.05108))
- **Contribution:** `contributions/2026-12-04_jpt-pruner-vla-lean` (#4934)
- **Verification:** Python `0/0/0` (`4c7c45831d077c36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Joint-Pruning Quadratic Savings proving pruning `nPrune >= 1` visual-patch and language tokens (`nKeep + nPrune = nFull`) strictly lowers quadratic self-attention cost `nKeep * nKeep < nFull * nFull` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (JPT-Pruner Joint Patch-Token Pruning Quadratic Attention-Savings Bound) (`0/0/0`):** exact arithmetic audit (`4c7c45831d077c36`).
