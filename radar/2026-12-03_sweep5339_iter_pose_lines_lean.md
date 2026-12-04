# Sweep #5339 — Iterative Pose Computation from Line Correspondences: Constructive Lean 4 Universal Plucker-Line Moment Orthogonality proving that for any 3D line direction `d = (d1, d2, d3)` and point `p = (p1, p2, p3)` over `Int`, the moment vector `m = d × p` is identically orthogonal to direction `d · (d × p) = 0` (`arXiv:2612.05421`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Stéphane Christy, Radu Horaud ([arXiv:2612.05421](https://arxiv.org/abs/2612.05421))
- **Contribution:** `contributions/2026-12-04_iter-pose-lines-lean` (#5175)
- **Verification:** Python `0/0/0` (`dbc26aed5d3d521b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Plucker-Line Moment Orthogonality proving that for any 3D line direction `d = (d1, d2, d3)` and point `p = (p1, p2, p3)` over `Int`, the moment vector `m = d × p` is identically orthogonal to direction `d · (d × p) = 0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Iterative Line-Correspondence Pose Computation Plucker Orthogonality Identity) (`0/0/0`):** exact arithmetic audit (`dbc26aed5d3d521b`).
