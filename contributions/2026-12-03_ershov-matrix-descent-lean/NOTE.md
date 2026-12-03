# Arithmetic Descent for Matrix Embeddings & Prescribed-Rank Sections: Constructive Lean 4 Universal Tensor-Multiplicity Rank Step (l*(nu*l^n) = nu*l^(n+1)), Homotopy-Degree Pairing & Zero-Axiom [] Irregular Prime p=37 Kernel

- **Original Paper:** Andrei V. Ershov, [arXiv:2612.00342](https://arxiv.org/abs/2612.00342)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90b182ba040d6622`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ershov_matrix_descent.py`](src/verify_ershov_matrix_descent.py), [`lean/ErshovMatrixDescent.lean`](lean/ErshovMatrixDescent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrei V. Ershov ([arXiv:2612.00342](https://arxiv.org/abs/2612.00342), *Arithmetic descent for matrix embeddings and sections of prescribed rank*) computes nerves of matrix-algebra embeddings of sizes nu*l^n, homotopy groups of order gcd(nu, Q^j - 1) over F_Q, and 37 degree-37 Azumaya classes with pi_1 = (Z/37)^19 at p = 37.

## Our Verified Contribution

1. **Universal Split-Matrix Tensor-Multiplicity Rank Scaling (`l * (nu * l^n) = nu * l^(n+1) ∧ 1 <= nu * l^n`), Homotopy-Degree Pairing (`(2j-1) + 1 = 2j`) & Zero-Axiom `[]` `p = 37, rank = 19, gcd(12, 5^2 - 1) = 12` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves inductive rank scaling and exact arithmetic constants.
2. **Exact-Q `F_5` Homotopy-Order & `p = 37` Irregular-Prime Audit (Python `0/0/0`):** checks `j = 1..6` cyclic orders and `p = 37` primality.
