# A quantum-compatible assembly-free finite element formulation for solids: Constructive Lean 4 Universal Assembly-Free Compression proving assembly-free element-local operator storage `1 <= mAf` strictly below globally assembled stiffness-matrix storage `mAsm` (`mAf < mAsm`) saves `mAsm - mAf` units with `1 ≤ mAsm - mAf`, `mAsm - mAf < mAsm`, and `(mAsm - mAf) + mAf = mAsm`.

- **Original Paper:** Annwesha Dutta, Saikat Sarkar, [arXiv:2611.38257](https://arxiv.org/abs/2611.38257)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7b5e8d47dce83c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcomp_af_fem.py`](src/verify_qcomp_af_fem.py), [`lean/QcompAfFem.lean`](lean/QcompAfFem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Annwesha Dutta, Saikat Sarkar ([arXiv:2611.38257](https://arxiv.org/abs/2611.38257), *A quantum-compatible assembly-free finite element formulation for solids*) study A quantum-compatible assembly-free finite element formulation for solids.

## Our Verified Contribution

1. **Universal Assembly-Free Compression proving assembly-free element-local operator storage `1 <= mAf` strictly below globally assembled stiffness-matrix storage `mAsm` (`mAf < mAsm`) saves `mAsm - mAf` units with `1 ≤ mAsm - mAf`, `mAsm - mAf < mAsm`, and `(mAsm - mAf) + mAf = mAsm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum-Compatible Assembly-Free Finite-Element Memory Reduction Bound) (Python `0/0/0`, `e7b5e8d47dce83c4`):** exact-Q/integer verification.
