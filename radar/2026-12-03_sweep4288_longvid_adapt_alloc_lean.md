# Sweep #4288 — Adaptive Token Allocation for Long Video Understanding: Constructive Lean 4 Universal adaptive-budget conservation proving reallocating `d <= bLo` tokens from low-salience video segments to high-salience keyframes preserves the exact fixed token budget (`(bHi + d) + bMid + (bLo - d) = bHi + bMid + bLo`) (`arXiv:2612.00990`)

- **Date (UTC):** 2026-12-04T12:05:26Z
- **Original author(s):** Joseph Huang, Yuning Huang, Fengqing Zhu ([arXiv:2612.00990](https://arxiv.org/abs/2612.00990))
- **Contribution:** `contributions/2026-12-04_longvid-adapt-alloc-lean` (#4185)
- **Verification:** Python `0/0/0` (`f6b9b4fc29f83c16`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal adaptive-budget conservation proving reallocating `d <= bLo` tokens from low-salience video segments to high-salience keyframes preserves the exact fixed token budget (`(bHi + d) + bMid + (bLo - d) = bHi + bMid + bLo`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Long-Video Adaptive Token-Allocation Rebalancing Conservation) (`0/0/0`):** exact arithmetic audit (`f6b9b4fc29f83c16`).
