# A Multi-Modal Approach to 3D Shape Classification: Fusing PointNet and Multi-View Convolutional Neural Networks: Constructive Lean 4 Universal multi-view fusion dimension monotonicity proving adding more rendered camera views (`v1 < v2`, `1 <= dView`) strictly expands the concatenated PointNet + MVCNN representation (`dPts + v1 * dView < dPts + v2 * dView`)

- **Original Paper:** Ameya Uppina, [arXiv:2612.01763](https://arxiv.org/abs/2612.01763)
- **Date (UTC):** 2026-12-04T09:44:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb42d5962c75ea07`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shape3d_mv_fusion.py`](src/verify_shape3d_mv_fusion.py), [`lean/Shape3dMvFusion.lean`](lean/Shape3dMvFusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ameya Uppina ([arXiv:2612.01763](https://arxiv.org/abs/2612.01763), *A Multi-Modal Approach to 3D Shape Classification: Fusing PointNet and Multi-View Convolutional Neural Networks*) study A Multi-Modal Approach to 3D Shape Classification: Fusing PointNet and Multi-View Convolutional Neural Networks.

## Our Verified Contribution

1. **Universal multi-view fusion dimension monotonicity proving adding more rendered camera views (`v1 < v2`, `1 <= dView`) strictly expands the concatenated PointNet + MVCNN representation (`dPts + v1 * dView < dPts + v2 * dView`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PointNet + MVCNN 3D-Shape Feature Concatenation Monotonicity) (Python `0/0/0`, `fb42d5962c75ea07`):** exact-Q/integer verification.
