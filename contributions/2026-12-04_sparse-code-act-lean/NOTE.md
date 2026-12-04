# Learning Reusable Actions from Demonstrations via Sparse Coding: Constructive Lean 4 Universal Sparse-Dictionary Support Conservation proving selecting `kActive` nonzero action primitives out of `dDict` dictionary atoms (`kActive + kZero = dDict`) satisfies `kActive <= dDict ∧ dDict - kActive = kZero`

- **Original Paper:** Yeonwoo Seo, Jeongsol Kim, Yoojin Oh, Jong Chul Ye, [arXiv:2612.05023](https://arxiv.org/abs/2612.05023)
- **Date (UTC):** 2026-12-04T18:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba546c6eb5ffda0e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sparse_code_act.py`](src/verify_sparse_code_act.py), [`lean/SparseCodeAct.lean`](lean/SparseCodeAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yeonwoo Seo, Jeongsol Kim, Yoojin Oh, Jong Chul Ye ([arXiv:2612.05023](https://arxiv.org/abs/2612.05023), *Learning Reusable Actions from Demonstrations via Sparse Coding*) study Learning Reusable Actions from Demonstrations via Sparse Coding.

## Our Verified Contribution

1. **Universal Sparse-Dictionary Support Conservation proving selecting `kActive` nonzero action primitives out of `dDict` dictionary atoms (`kActive + kZero = dDict`) satisfies `kActive <= dDict ∧ dDict - kActive = kZero` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse-Coding Reusable-Action Dictionary Sparsity-vs-Atom Partition Conservation) (Python `0/0/0`, `ba546c6eb5ffda0e`):** exact-Q/integer verification.
