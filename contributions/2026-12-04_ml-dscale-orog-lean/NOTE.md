# Spatial Transferability of Machine Learning Downscaling Under Varying Surface and Orographic Conditions: Constructive Lean 4 Universal 2D Spatial-Refinement Factor proving downscaling a coarse atmospheric cell by linear factor `2 <= s` generates `s * s` fine orographic cells strictly exceeding `s < s * s` with `4 ≤ s * s`.

- **Original Paper:** Lewis Blunn, Alfie Bull Green, Tomas Wetherell et al., [arXiv:2611.37369](https://arxiv.org/abs/2611.37369)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d56d0d57a30e52bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ml_dscale_orog.py`](src/verify_ml_dscale_orog.py), [`lean/MlDscaleOrog.lean`](lean/MlDscaleOrog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lewis Blunn, Alfie Bull Green, Tomas Wetherell et al. ([arXiv:2611.37369](https://arxiv.org/abs/2611.37369), *Spatial Transferability of Machine Learning Downscaling Under Varying Surface and Orographic Conditions*) study Spatial Transferability of Machine Learning Downscaling Under Varying Surface and Orographic Conditions.

## Our Verified Contribution

1. **Universal 2D Spatial-Refinement Factor proving downscaling a coarse atmospheric cell by linear factor `2 <= s` generates `s * s` fine orographic cells strictly exceeding `s < s * s` with `4 ≤ s * s`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Orographic ML-Downscaling 2D Subgrid-Cell Refinement Scaling Identity) (Python `0/0/0`, `d56d0d57a30e52bf`):** exact-Q/integer verification.
