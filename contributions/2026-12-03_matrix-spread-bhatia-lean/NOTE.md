# Matrix Spread Bounds via Positive Linear Maps and Applications: Constructive Lean 4 Universal Bhatia-Davis / Popoviciu Spectral-Spread Algebraic Identity & Lower Bound (4*var <= spread^2)

- **Original Paper:** Mamta Verma, Ravinder Kumar, [arXiv:2612.01024](https://arxiv.org/abs/2612.01024)
- **Date (UTC):** 2026-12-03T21:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8557c1bcaf58ac19`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_matrix_spread_bhatia.py`](src/verify_matrix_spread_bhatia.py), [`lean/MatrixSpreadBhatia.lean`](lean/MatrixSpreadBhatia.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mamta Verma, Ravinder Kumar ([arXiv:2612.01024](https://arxiv.org/abs/2612.01024), *Matrix Spread Bounds via Positive Linear Maps and Applications*) refine Hermitian matrix spread and graph signless-Laplacian spread lower bounds via positive linear maps and Bhatia-Davis inequalities.

## Our Verified Contribution

1. **Universal Bhatia-Davis / Popoviciu Spectral-Spread Algebraic Identity & Lower Bound (4*var <= spread^2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Spectral Variance & Popoviciu Spread Audit (Python `0/0/0`, `8557c1bcaf58ac19`):** exact-Q/integer verification.
