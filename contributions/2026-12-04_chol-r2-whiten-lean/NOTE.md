# It Cancels: $O(r^2)$ Cholesky Updates for Whitened Operators: Constructive Lean 4 Universal low-rank Cholesky complexity bound proving quadratic update cost `r * r` strictly beats cubic refactorization `r * (r * r)` for every rank `2 <= r`

- **Original Paper:** Anupama Sridhar, Jack Shi, Ravi Deshpande, Jack Li, Michael Snyder, Alexander Johansen, [arXiv:2612.00246](https://arxiv.org/abs/2612.00246)
- **Date (UTC):** 2026-12-04T07:17:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`874ae4287f8a42b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chol_r2_whiten.py`](src/verify_chol_r2_whiten.py), [`lean/CholR2Whiten.lean`](lean/CholR2Whiten.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anupama Sridhar, Jack Shi, Ravi Deshpande, Jack Li, Michael Snyder, Alexander Johansen ([arXiv:2612.00246](https://arxiv.org/abs/2612.00246), *It Cancels: $O(r^2)$ Cholesky Updates for Whitened Operators*) study It Cancels: $O(r^2)$ Cholesky Updates for Whitened Operators.

## Our Verified Contribution

1. **Universal low-rank Cholesky complexity bound proving quadratic update cost `r * r` strictly beats cubic refactorization `r * (r * r)` for every rank `2 <= r` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Whitened-Operator O(r^2) vs O(r^3) Cholesky-Update Complexity Dominance) (Python `0/0/0`, `874ae4287f8a42b8`):** exact-Q/integer verification.
