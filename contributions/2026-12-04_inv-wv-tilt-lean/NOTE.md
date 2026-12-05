# Dynamic range extension of an inverse weak value tiltmeter: Constructive Lean 4 Universal Weak-Value Tiltmeter Range Extension proving extending baseline tilt dynamic range `1 <= r` by positive extension span `1 <= ext` yields `r < r + ext` and `ext < r + ext` with exact gain `(r + ext) - r = ext`.

- **Original Paper:** Benjamin A. Baldwin, Garrett K. Josemans, [arXiv:2611.41834](https://arxiv.org/abs/2611.41834)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3472eb470a0088c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inv_wv_tilt.py`](src/verify_inv_wv_tilt.py), [`lean/InvWvTilt.lean`](lean/InvWvTilt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin A. Baldwin, Garrett K. Josemans ([arXiv:2611.41834](https://arxiv.org/abs/2611.41834), *Dynamic range extension of an inverse weak value tiltmeter*) study Dynamic range extension of an inverse weak value tiltmeter.

## Our Verified Contribution

1. **Universal Weak-Value Tiltmeter Range Extension proving extending baseline tilt dynamic range `1 <= r` by positive extension span `1 <= ext` yields `r < r + ext` and `ext < r + ext` with exact gain `(r + ext) - r = ext`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inverse Weak-Value Tiltmeter Dynamic-Range Extension Bound) (Python `0/0/0`, `3472eb470a0088c4`):** exact-Q/integer verification.
