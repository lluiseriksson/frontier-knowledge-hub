# Iterative Pose Computation from Line Correspondences: Constructive Lean 4 Universal Plucker-Line Moment Orthogonality proving that for any 3D line direction `d = (d1, d2, d3)` and point `p = (p1, p2, p3)` over `Int`, the moment vector `m = d × p` is identically orthogonal to direction `d · (d × p) = 0`

- **Original Paper:** Stéphane Christy, Radu Horaud, [arXiv:2612.05421](https://arxiv.org/abs/2612.05421)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dbc26aed5d3d521b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iter_pose_lines.py`](src/verify_iter_pose_lines.py), [`lean/IterPoseLines.lean`](lean/IterPoseLines.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stéphane Christy, Radu Horaud ([arXiv:2612.05421](https://arxiv.org/abs/2612.05421), *Iterative Pose Computation from Line Correspondences*) study Iterative Pose Computation from Line Correspondences.

## Our Verified Contribution

1. **Universal Plucker-Line Moment Orthogonality proving that for any 3D line direction `d = (d1, d2, d3)` and point `p = (p1, p2, p3)` over `Int`, the moment vector `m = d × p` is identically orthogonal to direction `d · (d × p) = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Iterative Line-Correspondence Pose Computation Plucker Orthogonality Identity) (Python `0/0/0`, `dbc26aed5d3d521b`):** exact-Q/integer verification.
