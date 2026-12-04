# Sweep #4153 — Consecutive Action Chunks Generation for Vision-Language-Action Models: Constructive Lean 4 Universal action-chunk amortization proving predicting `2 <= K` consecutive robot actions per VLA query across `1 <= M` chunks requires strictly fewer model forward passes than single-step control (`M < M * K`) (`arXiv:2612.01298`)

- **Date (UTC):** 2026-12-04T09:45:26Z
- **Original author(s):** Xiaojie Zhang, Qichen Tan, Jinghao Zhou, Pengfei Zhang, Ziyi Liu, Zhijun Li ([arXiv:2612.01298](https://arxiv.org/abs/2612.01298))
- **Contribution:** `contributions/2026-12-04_vla-consec-chunks-lean` (#4053)
- **Verification:** Python `0/0/0` (`5c7b1e5768f70977`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal action-chunk amortization proving predicting `2 <= K` consecutive robot actions per VLA query across `1 <= M` chunks requires strictly fewer model forward passes than single-step control (`M < M * K`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Consecutive VLA Action-Chunk Inference Speedup Dominance) (`0/0/0`):** exact arithmetic audit (`5c7b1e5768f70977`).
