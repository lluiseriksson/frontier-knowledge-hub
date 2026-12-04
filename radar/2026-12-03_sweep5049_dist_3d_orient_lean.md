# Sweep #5049 — Distributional Estimation of 3D Object Orientation: Constructive Lean 4 Universal Orientation-Bin Simplex Conservation proving multimodal orientation histogram weights `w1 + w2 + wRest = wTot` enforce `w1 <= wTot ∧ w1 + w2 <= wTot ∧ wTot - (w1 + w2) = wRest` (`arXiv:2612.05063`)

- **Date (UTC):** 2026-12-04T19:00:05Z
- **Original author(s):** Minjoon Kim, Chunghyun Park, Minsu Cho ([arXiv:2612.05063](https://arxiv.org/abs/2612.05063))
- **Contribution:** `contributions/2026-12-04_dist-3d-orient-lean` (#4903)
- **Verification:** Python `0/0/0` (`dfe62daf8eef052b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Orientation-Bin Simplex Conservation proving multimodal orientation histogram weights `w1 + w2 + wRest = wTot` enforce `w1 <= wTot ∧ w1 + w2 <= wTot ∧ wTot - (w1 + w2) = wRest` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Distributional 3D Object-Orientation SO(3)-Simplex Probability Conservation) (`0/0/0`):** exact arithmetic audit (`dfe62daf8eef052b`).
