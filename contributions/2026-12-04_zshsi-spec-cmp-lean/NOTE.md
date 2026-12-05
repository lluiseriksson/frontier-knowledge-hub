# ZSHSI: Zero-Shot Hyperspectral Compression via Spectral Dimensionality Reduction: Constructive Lean 4 Universal Spectral-Band Compression proving projecting `bRaw` hyperspectral bands onto `bRed < bRaw` principal spectral components across `1 <= nPix` spatial pixels strictly lowers cube storage `nPix * bRed < nPix * bRaw` by exact savings `nPix * (bRaw - bRed)`.

- **Original Paper:** Mengyu Zhao, Yongyu Xie, Ali Zafari, Shirin Jalali, [arXiv:2612.04809](https://arxiv.org/abs/2612.04809)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cbafd58b1dbc49f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zshsi_spec_cmp.py`](src/verify_zshsi_spec_cmp.py), [`lean/ZshsiSpecCmp.lean`](lean/ZshsiSpecCmp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengyu Zhao, Yongyu Xie, Ali Zafari, Shirin Jalali ([arXiv:2612.04809](https://arxiv.org/abs/2612.04809), *ZSHSI: Zero-Shot Hyperspectral Compression via Spectral Dimensionality Reduction*) study ZSHSI: Zero-Shot Hyperspectral Compression via Spectral Dimensionality Reduction.

## Our Verified Contribution

1. **Universal Spectral-Band Compression proving projecting `bRaw` hyperspectral bands onto `bRed < bRaw` principal spectral components across `1 <= nPix` spatial pixels strictly lowers cube storage `nPix * bRed < nPix * bRaw` by exact savings `nPix * (bRaw - bRed)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Shot Hyperspectral Spectral-Dimensionality Compression Savings) (Python `0/0/0`, `6cbafd58b1dbc49f`):** exact-Q/integer verification.
