# AI-Q: Quadrature by Learned Reconstruction for the Material Point Method: Constructive Lean 4 Universal MPM Quadrature-Point Reduction proving replacing `mpm` particles per cell with `1 <= aiq` (`aiq < mpm`) learned quadrature points saves `mpm - aiq` evaluations with `1 ≤ mpm - aiq`, `mpm - aiq < mpm`, and `(mpm - aiq) + aiq = mpm`.

- **Original Paper:** Yupeng Jiang, Minchen Li, [arXiv:2611.41464](https://arxiv.org/abs/2611.41464)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b9489158ea6971f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aiq_mpm_quad.py`](src/verify_aiq_mpm_quad.py), [`lean/AiqMpmQuad.lean`](lean/AiqMpmQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yupeng Jiang, Minchen Li ([arXiv:2611.41464](https://arxiv.org/abs/2611.41464), *AI-Q: Quadrature by Learned Reconstruction for the Material Point Method*) study AI-Q: Quadrature by Learned Reconstruction for the Material Point Method.

## Our Verified Contribution

1. **Universal MPM Quadrature-Point Reduction proving replacing `mpm` particles per cell with `1 <= aiq` (`aiq < mpm`) learned quadrature points saves `mpm - aiq` evaluations with `1 ≤ mpm - aiq`, `mpm - aiq < mpm`, and `(mpm - aiq) + aiq = mpm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AI-Q Material-Point-Method Learned-Quadrature Sample Savings Identity) (Python `0/0/0`, `9b9489158ea6971f`):** exact-Q/integer verification.
