# Gaia Data Release 4: Diffuse light imaging: Constructive Lean 4 Universal PSF-subtracted diffuse-excess decomposition theorem (`Ftot = Fpsf + Fdiff`)

- **Original Paper:** D. L. Harrison, H. Cánovas, S. T. Hodgkin, P. W. Burgess, F. De Angeli, D. W. Evans, [arXiv:2612.03891](https://arxiv.org/abs/2612.03891)
- **Date (UTC):** 2026-12-03T22:40:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ac80235fdd0640b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_diffuse_psf.py`](src/verify_gaia_diffuse_psf.py), [`lean/GaiaDiffusePsf.lean`](lean/GaiaDiffusePsf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

D. L. Harrison, H. Cánovas, S. T. Hodgkin, P. W. Burgess, F. De Angeli, D. W. Evans ([arXiv:2612.03891](https://arxiv.org/abs/2612.03891), *Gaia Data Release 4: Diffuse light imaging*) study Gaia Data Release 4: Diffuse light imaging.

## Our Verified Contribution

1. **Universal PSF-subtracted diffuse-excess decomposition theorem (`Ftot = Fpsf + Fdiff`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Diffuse Light Imaging: PSF-Subtracted Residual Decomposition Theorem) (Python `0/0/0`, `1ac80235fdd0640b`):** exact-Q/integer verification.
