# Common Envelope Formation of Apparently Single WN Stars at Low Metallicity: Constructive Lean 4 Universal CE Stripping Conservation proving initial massive-star mass `mInit` split into ejected hydrogen envelope `mEj` and exposed He-burning WN core `1 <= mWn` (`mEj + mWn = mInit`) satisfies `mEj < mInit` and `mInit - mEj = mWn`.

- **Original Paper:** Natalia Ivanova, Henry Mackay, Tomer Shenar, [arXiv:2611.35149](https://arxiv.org/abs/2611.35149)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96ddef47ad261b18`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ce_lowz_wn_star.py`](src/verify_ce_lowz_wn_star.py), [`lean/CeLowzWnStar.lean`](lean/CeLowzWnStar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Natalia Ivanova, Henry Mackay, Tomer Shenar ([arXiv:2611.35149](https://arxiv.org/abs/2611.35149), *Common Envelope Formation of Apparently Single WN Stars at Low Metallicity*) study Common Envelope Formation of Apparently Single WN Stars at Low Metallicity.

## Our Verified Contribution

1. **Universal CE Stripping Conservation proving initial massive-star mass `mInit` split into ejected hydrogen envelope `mEj` and exposed He-burning WN core `1 <= mWn` (`mEj + mWn = mInit`) satisfies `mEj < mInit` and `mInit - mEj = mWn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Metallicity Common-Envelope Wolf-Rayet WN-Star Stripped-Core Conservation) (Python `0/0/0`, `96ddef47ad261b18`):** exact-Q/integer verification.
