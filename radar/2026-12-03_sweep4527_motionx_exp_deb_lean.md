# Sweep #4527 — MotionX: Motion Deblurring through Exposure Decomposition: Constructive Lean 4 Universal Sub-Exposure Motion-Blur Reduction proving splitting exposure into `kSub >= 2` sharp slices of duration `dt >= 1` strictly shortens per-slice integration `dt < kSub * dt` (`arXiv:2612.00266`)

- **Date (UTC):** 2026-12-04T12:06:20Z
- **Original author(s):** Yu Liang, Yueqian Lin, Lixun Zhang, Lichen Zhu, Hai Helen Li, Yiran Chen ([arXiv:2612.00266](https://arxiv.org/abs/2612.00266))
- **Contribution:** `contributions/2026-12-04_motionx-exp-deb-lean` (#4424)
- **Verification:** Python `0/0/0` (`9e979c3939c9768d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sub-Exposure Motion-Blur Reduction proving splitting exposure into `kSub >= 2` sharp slices of duration `dt >= 1` strictly shortens per-slice integration `dt < kSub * dt` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MotionX Sub-Exposure Temporal Decomposition Bound) (`0/0/0`):** exact arithmetic audit (`9e979c3939c9768d`).
