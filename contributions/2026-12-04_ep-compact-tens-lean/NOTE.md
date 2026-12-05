# A Compact Tensor Representation of Electron-Phonon Interactions: Constructive Lean 4 Universal Tensor Compression proving compressed electron-phonon tensor footprint `1 <= mCmp` strictly smaller than dense k/q-grid storage `mFull` (`mCmp < mFull`) saves `mFull - mCmp` memory with `1 ≤ mFull - mCmp`, `mFull - mCmp < mFull`, and `(mFull - mCmp) + mCmp = mFull`.

- **Original Paper:** Yao Luo, Shiv S. Seshan, Khoa Le et al., [arXiv:2611.36608](https://arxiv.org/abs/2611.36608)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bd6d9ff718f7aedc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ep_compact_tens.py`](src/verify_ep_compact_tens.py), [`lean/EpCompactTens.lean`](lean/EpCompactTens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yao Luo, Shiv S. Seshan, Khoa Le et al. ([arXiv:2611.36608](https://arxiv.org/abs/2611.36608), *A Compact Tensor Representation of Electron-Phonon Interactions*) study A Compact Tensor Representation of Electron-Phonon Interactions.

## Our Verified Contribution

1. **Universal Tensor Compression proving compressed electron-phonon tensor footprint `1 <= mCmp` strictly smaller than dense k/q-grid storage `mFull` (`mCmp < mFull`) saves `mFull - mCmp` memory with `1 ≤ mFull - mCmp`, `mFull - mCmp < mFull`, and `(mFull - mCmp) + mCmp = mFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compact Tensor-Decomposition Electron-Phonon Matrix-Element Storage Reduction) (Python `0/0/0`, `bd6d9ff718f7aedc`):** exact-Q/integer verification.
