# Sweep #6606 — ZSHSI: Zero-Shot Hyperspectral Compression via Spectral Dimensionality Reduction: Constructive Lean 4 Universal Spectral-Band Compression proving projecting `bRaw` hyperspectral bands onto `bRed < bRaw` principal spectral components across `1 <= nPix` spatial pixels strictly lowers cube storage `nPix * bRed < nPix * bRaw` by exact savings `nPix * (bRaw - bRed)`. (`arXiv:2612.04809`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Mengyu Zhao, Yongyu Xie, Ali Zafari, Shirin Jalali ([arXiv:2612.04809](https://arxiv.org/abs/2612.04809))
- **Contribution:** `contributions/2026-12-04_zshsi-spec-cmp-lean` (#6345)
- **Verification:** Python `0/0/0` (`6cbafd58b1dbc49f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spectral-Band Compression proving projecting `bRaw` hyperspectral bands onto `bRed < bRaw` principal spectral components across `1 <= nPix` spatial pixels strictly lowers cube storage `nPix * bRed < nPix * bRaw` by exact savings `nPix * (bRaw - bRed)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Zero-Shot Hyperspectral Spectral-Dimensionality Compression Savings) (`0/0/0`):** exact arithmetic audit (`6cbafd58b1dbc49f`).
