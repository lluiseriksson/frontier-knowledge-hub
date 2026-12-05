# Sweep #6608 — 2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling: Constructive Lean 4 Universal Bitrate-Saving Identity proving content-adaptive compression factor `2 <= fac` reducing positive compressed bitrate `1 <= rCmp` from raw bitrate `fac * rCmp` strictly lowers transmission rate `rCmp < fac * rCmp` by exact saved bits `(fac - 1) * rCmp`. (`arXiv:2612.04940`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Yuhan Liu, Jun Xu, Fengxi Zhang, Zhengxue Cheng, Li Song ([arXiv:2612.04940](https://arxiv.org/abs/2612.04940))
- **Contribution:** `contributions/2026-12-04_speech-2d-tfc-lean` (#6347)
- **Verification:** Python `0/0/0` (`ba0debef75fb5560`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bitrate-Saving Identity proving content-adaptive compression factor `2 <= fac` reducing positive compressed bitrate `1 <= rCmp` from raw bitrate `fac * rCmp` strictly lowers transmission rate `rCmp < fac * rCmp` by exact saved bits `(fac - 1) * rCmp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (2D Time-Frequency Learned Speech Codec Bitrate Compression Bound) (`0/0/0`):** exact arithmetic audit (`ba0debef75fb5560`).
