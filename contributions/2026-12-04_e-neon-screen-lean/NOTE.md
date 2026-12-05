# Substrate Screening for Compact Electron-on-Neon Multiqubit Architectures: Constructive Lean 4 Universal Qubit-Pitch Reduction proving metallic substrate screening shrinking inter-qubit spacing from unscreened `p0` to compact `1 <= pScr` (`pScr < p0`) saves `p0 - pScr` footprint with `1 ≤ p0 - pScr`, `p0 - pScr < p0`, and `(p0 - pScr) + pScr = p0`.

- **Original Paper:** Toshiaki Kanai, Chuanwei Zhang, [arXiv:2611.40022](https://arxiv.org/abs/2611.40022)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c6c804c05b61461`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_e_neon_screen.py`](src/verify_e_neon_screen.py), [`lean/ENeonScreen.lean`](lean/ENeonScreen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Toshiaki Kanai, Chuanwei Zhang ([arXiv:2611.40022](https://arxiv.org/abs/2611.40022), *Substrate Screening for Compact Electron-on-Neon Multiqubit Architectures*) study Substrate Screening for Compact Electron-on-Neon Multiqubit Architectures.

## Our Verified Contribution

1. **Universal Qubit-Pitch Reduction proving metallic substrate screening shrinking inter-qubit spacing from unscreened `p0` to compact `1 <= pScr` (`pScr < p0`) saves `p0 - pScr` footprint with `1 ≤ p0 - pScr`, `p0 - pScr < p0`, and `(p0 - pScr) + pScr = p0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-on-Neon Substrate-Screened Multiqubit Pitch-Compaction Bound) (Python `0/0/0`, `3c6c804c05b61461`):** exact-Q/integer verification.
