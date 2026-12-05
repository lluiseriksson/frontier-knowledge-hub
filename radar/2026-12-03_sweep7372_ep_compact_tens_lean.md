# Sweep #7372 — A Compact Tensor Representation of Electron-Phonon Interactions: Constructive Lean 4 Universal Tensor Compression proving compressed electron-phonon tensor footprint `1 <= mCmp` strictly smaller than dense k/q-grid storage `mFull` (`mCmp < mFull`) saves `mFull - mCmp` memory with `1 ≤ mFull - mCmp`, `mFull - mCmp < mFull`, and `(mFull - mCmp) + mCmp = mFull`. (`arXiv:2611.36608`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Yao Luo, Shiv S. Seshan, Khoa Le et al. ([arXiv:2611.36608](https://arxiv.org/abs/2611.36608))
- **Contribution:** `contributions/2026-12-04_ep-compact-tens-lean` (#7110)
- **Verification:** Python `0/0/0` (`bd6d9ff718f7aedc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tensor Compression proving compressed electron-phonon tensor footprint `1 <= mCmp` strictly smaller than dense k/q-grid storage `mFull` (`mCmp < mFull`) saves `mFull - mCmp` memory with `1 ≤ mFull - mCmp`, `mFull - mCmp < mFull`, and `(mFull - mCmp) + mCmp = mFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Compact Tensor-Decomposition Electron-Phonon Matrix-Element Storage Reduction) (`0/0/0`):** exact arithmetic audit (`bd6d9ff718f7aedc`).
