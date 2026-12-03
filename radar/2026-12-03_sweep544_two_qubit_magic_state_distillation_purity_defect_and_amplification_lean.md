# Sweep #544 — Two-Qubit Stabilizer Magic-State Distillation: Constructive Lean 4 Exact Purity-Defect Factorization, z-Amplification & Clifford S-Gate Covariance (`arXiv:2612.01970`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Yiding Zhang & Yunzhe Zheng ([arXiv:2612.01970](https://arxiv.org/abs/2612.01970))
- **Contribution:** `contributions/2026-12-03_two-qubit-magic-state-distillation-purity-defect-and-amplification-lean` (#528)
- **Verification:** Python `0/0/0` (`ddcf29eb865d27cc`), Lean 4.36.0 `5/5` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Purity-Defect Factorization & Strict `z`-Amplification (Lean 4 `5/5`, `0 Classical.choice`):** proves `purityDefect(v') = purityDefect(v) * (r^2+x^2+y^2-z^2)`, `z'r - zr' = z(r-z)(r+z)`, and Clifford `S`-covariance.
  - **215-State Exact `Q(i)` Density-Matrix Audit (`0/0/0`):** verifies exact `4×4` stabilizer projection reductions and 107 strict `z`-amplifications.
