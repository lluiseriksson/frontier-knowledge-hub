# Sweep #5037 — CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion: Constructive Lean 4 Universal Diffusion-Step Acceleration Bound proving skipping `sSkip >= 1` redundant DiT denoising blocks (`sRun + sSkip = sFull`) strictly reduces total inference cost `sRun * cBlk < sFull * cBlk` for per-block cost `cBlk >= 1` (`arXiv:2612.05037`)

- **Date (UTC):** 2026-12-04T19:00:02Z
- **Original author(s):** Houze Zhu, Yuan Zhang, Tao Huang ([arXiv:2612.05037](https://arxiv.org/abs/2612.05037))
- **Contribution:** `contributions/2026-12-04_cole-vid-diff-lean` (#4891)
- **Verification:** Python `0/0/0` (`9d78e549e8b968f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Diffusion-Step Acceleration Bound proving skipping `sSkip >= 1` redundant DiT denoising blocks (`sRun + sSkip = sFull`) strictly reduces total inference cost `sRun * cBlk < sFull * cBlk` for per-block cost `cBlk >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoLE Video-Diffusion Coordinated Step-Skip Acceleration Bound) (`0/0/0`):** exact arithmetic audit (`9d78e549e8b968f2`).
