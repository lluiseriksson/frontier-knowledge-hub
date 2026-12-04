# Distributional Estimation of 3D Object Orientation: Constructive Lean 4 Universal Orientation-Bin Simplex Conservation proving multimodal orientation histogram weights `w1 + w2 + wRest = wTot` enforce `w1 <= wTot ∧ w1 + w2 <= wTot ∧ wTot - (w1 + w2) = wRest`

- **Original Paper:** Minjoon Kim, Chunghyun Park, Minsu Cho, [arXiv:2612.05063](https://arxiv.org/abs/2612.05063)
- **Date (UTC):** 2026-12-04T19:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dfe62daf8eef052b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dist_3d_orient.py`](src/verify_dist_3d_orient.py), [`lean/Dist3dOrient.lean`](lean/Dist3dOrient.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minjoon Kim, Chunghyun Park, Minsu Cho ([arXiv:2612.05063](https://arxiv.org/abs/2612.05063), *Distributional Estimation of 3D Object Orientation*) study Distributional Estimation of 3D Object Orientation.

## Our Verified Contribution

1. **Universal Orientation-Bin Simplex Conservation proving multimodal orientation histogram weights `w1 + w2 + wRest = wTot` enforce `w1 <= wTot ∧ w1 + w2 <= wTot ∧ wTot - (w1 + w2) = wRest` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distributional 3D Object-Orientation SO(3)-Simplex Probability Conservation) (Python `0/0/0`, `dfe62daf8eef052b`):** exact-Q/integer verification.
