# Eq-WaLa: Equivariant Augmentation and Regularization for Wavelet Latent Flow Matching: Constructive Lean 4 Universal 3D C4-rotation isometry proving quarter-turn rotation `(x, y, z) -> (-y, x, z)` preserves exact squared Euclidean norm `(-y)*(-y) + x*x + z*z = x*x + y*y + z*z` for all `x, y, z : Int`

- **Original Paper:** Ka-Hei Hui, Arianna Rampini, Pradyumna Reddy, Mehdi Safaee, Aditya Sanghi, Pradeep Kumar Jayaraman, [arXiv:2612.03882](https://arxiv.org/abs/2612.03882)
- **Date (UTC):** 2026-12-04T04:50:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a00eb210ae8ab8dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eqwala_rot_invar.py`](src/verify_eqwala_rot_invar.py), [`lean/EqwalaRotInvar.lean`](lean/EqwalaRotInvar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ka-Hei Hui, Arianna Rampini, Pradyumna Reddy, Mehdi Safaee, Aditya Sanghi, Pradeep Kumar Jayaraman ([arXiv:2612.03882](https://arxiv.org/abs/2612.03882), *Eq-WaLa: Equivariant Augmentation and Regularization for Wavelet Latent Flow Matching*) study Eq-WaLa: Equivariant Augmentation and Regularization for Wavelet Latent Flow Matching.

## Our Verified Contribution

1. **Universal 3D C4-rotation isometry proving quarter-turn rotation `(x, y, z) -> (-y, x, z)` preserves exact squared Euclidean norm `(-y)*(-y) + x*x + z*z = x*x + y*y + z*z` for all `x, y, z : Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Eq-WaLa 3D Wavelet-Latent 90-Degree Rotation Isometric Norm Invariance) (Python `0/0/0`, `a00eb210ae8ab8dd`):** exact-Q/integer verification.
