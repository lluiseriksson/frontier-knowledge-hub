# Sweep #7286 — A quantum-compatible assembly-free finite element formulation for solids: Constructive Lean 4 Universal Assembly-Free Compression proving assembly-free element-local operator storage `1 <= mAf` strictly below globally assembled stiffness-matrix storage `mAsm` (`mAf < mAsm`) saves `mAsm - mAf` units with `1 ≤ mAsm - mAf`, `mAsm - mAf < mAsm`, and `(mAsm - mAf) + mAf = mAsm`. (`arXiv:2611.38257`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Annwesha Dutta, Saikat Sarkar ([arXiv:2611.38257](https://arxiv.org/abs/2611.38257))
- **Contribution:** `contributions/2026-12-04_qcomp-af-fem-lean` (#7024)
- **Verification:** Python `0/0/0` (`e7b5e8d47dce83c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Assembly-Free Compression proving assembly-free element-local operator storage `1 <= mAf` strictly below globally assembled stiffness-matrix storage `mAsm` (`mAf < mAsm`) saves `mAsm - mAf` units with `1 ≤ mAsm - mAf`, `mAsm - mAf < mAsm`, and `(mAsm - mAf) + mAf = mAsm`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quantum-Compatible Assembly-Free Finite-Element Memory Reduction Bound) (`0/0/0`):** exact arithmetic audit (`e7b5e8d47dce83c4`).
