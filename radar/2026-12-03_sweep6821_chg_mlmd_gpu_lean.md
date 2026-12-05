# Sweep #6821 — Scaling charge-aware machine learning molecular dynamics through memory-bounded GPU streaming: Constructive Lean 4 Universal Memory-Bounded Streaming Savings proving GPU streaming capping peak memory at `1 <= mStrm` below full-graph requirement `mFull` (`mStrm < mFull`) saves `mFull - mStrm` GB with `1 ≤ mFull - mStrm`, `mFull - mStrm < mFull`, and `(mFull - mStrm) + mStrm = mFull`. (`arXiv:2611.37665`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Xiaoyun Yu, Yicheng Chen, Peichen Zhong ([arXiv:2611.37665](https://arxiv.org/abs/2611.37665))
- **Contribution:** `contributions/2026-12-04_chg-mlmd-gpu-lean` (#6560)
- **Verification:** Python `0/0/0` (`fb1c262c35008854`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Memory-Bounded Streaming Savings proving GPU streaming capping peak memory at `1 <= mStrm` below full-graph requirement `mFull` (`mStrm < mFull`) saves `mFull - mStrm` GB with `1 ≤ mFull - mStrm`, `mFull - mStrm < mFull`, and `(mFull - mStrm) + mStrm = mFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Charge-Aware GPU-Streaming MLMD Peak-VRAM Footprint Reduction Identity) (`0/0/0`):** exact arithmetic audit (`fb1c262c35008854`).
