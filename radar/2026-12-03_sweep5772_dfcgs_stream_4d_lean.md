# Sweep #5772 — D-FCGS++: Enhanced Feedforward Compression of Dynamic Gaussian Splatting for Streamable Free-Viewpoint Videos: Constructive Lean 4 Universal Free-Viewpoint Bitrate Savings proving compressing dynamic 4DGS frames from `bRaw` to `bComp < bRaw` bits across `F >= 1` video frames strictly cuts streaming volume `F * bComp < F * bRaw` by exact `F * (bRaw - bComp)` (`arXiv:2612.04449`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Zhengxue Cheng, Tingxi Chen, Wenkang Zhang, Li Song, Wenjun Zhang ([arXiv:2612.04449](https://arxiv.org/abs/2612.04449))
- **Contribution:** `contributions/2026-12-04_dfcgs-stream-4d-lean` (#5596)
- **Verification:** Python `0/0/0` (`80f54765ede70de0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Free-Viewpoint Bitrate Savings proving compressing dynamic 4DGS frames from `bRaw` to `bComp < bRaw` bits across `F >= 1` video frames strictly cuts streaming volume `F * bComp < F * bRaw` by exact `F * (bRaw - bComp)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (D-FCGS++ Streamable 4D Gaussian Splatting Bitrate-Compression Bound) (`0/0/0`):** exact arithmetic audit (`80f54765ede70de0`).
