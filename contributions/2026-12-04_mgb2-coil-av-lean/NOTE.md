# A self-field electromagnetic behavior of the MgB2 coil analyzed with the A-V formulation-based finite element method: Constructive Lean 4 Universal Quench-Safety Margin proving self-field critical current `iCrit` decomposed into operating coil transport current `iOp` and positive quench safety margin `1 <= iMar` (`iOp + iMar = iCrit`) satisfies `iOp < iCrit` and `iCrit - iOp = iMar`.

- **Original Paper:** Alexander Chervyakov, [arXiv:2611.36696](https://arxiv.org/abs/2611.36696)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b1b353af60a3f08`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mgb2_coil_av.py`](src/verify_mgb2_coil_av.py), [`lean/Mgb2CoilAv.lean`](lean/Mgb2CoilAv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Chervyakov ([arXiv:2611.36696](https://arxiv.org/abs/2611.36696), *A self-field electromagnetic behavior of the MgB2 coil analyzed with the A-V formulation-based finite element method*) study A self-field electromagnetic behavior of the MgB2 coil analyzed with the A-V formulation-based finite element method.

## Our Verified Contribution

1. **Universal Quench-Safety Margin proving self-field critical current `iCrit` decomposed into operating coil transport current `iOp` and positive quench safety margin `1 <= iMar` (`iOp + iMar = iCrit`) satisfies `iOp < iCrit` and `iCrit - iOp = iMar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MgB2 Superconducting-Coil Self-Field Critical-Current Safety-Margin Conservation) (Python `0/0/0`, `8b1b353af60a3f08`):** exact-Q/integer verification.
