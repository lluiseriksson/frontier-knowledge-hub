# Sweep #7363 — A self-field electromagnetic behavior of the MgB2 coil analyzed with the A-V formulation-based finite element method: Constructive Lean 4 Universal Quench-Safety Margin proving self-field critical current `iCrit` decomposed into operating coil transport current `iOp` and positive quench safety margin `1 <= iMar` (`iOp + iMar = iCrit`) satisfies `iOp < iCrit` and `iCrit - iOp = iMar`. (`arXiv:2611.36696`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Alexander Chervyakov ([arXiv:2611.36696](https://arxiv.org/abs/2611.36696))
- **Contribution:** `contributions/2026-12-04_mgb2-coil-av-lean` (#7101)
- **Verification:** Python `0/0/0` (`8b1b353af60a3f08`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quench-Safety Margin proving self-field critical current `iCrit` decomposed into operating coil transport current `iOp` and positive quench safety margin `1 <= iMar` (`iOp + iMar = iCrit`) satisfies `iOp < iCrit` and `iCrit - iOp = iMar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MgB2 Superconducting-Coil Self-Field Critical-Current Safety-Margin Conservation) (`0/0/0`):** exact arithmetic audit (`8b1b353af60a3f08`).
