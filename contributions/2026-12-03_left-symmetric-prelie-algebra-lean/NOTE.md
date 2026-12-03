# Geometric Classification of Left-Symmetric (Pre-Lie) Algebras: Constructive Lean 4 Universal Lie-Admissibility Jacobi Theorem, Universal 2D Non-Associative Pre-Lie Identity & Zero-Axiom [] aff(1) Witness Kernel

- **Original Paper:** Kobiljon Abdurasulov, Nigora Daukeyeva, Azamat Saydaliyev, [arXiv:2612.03379](https://arxiv.org/abs/2612.03379)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9dd440bfc3218775`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_left_symmetric_prelie_algebra.py`](src/verify_left_symmetric_prelie_algebra.py), [`lean/LeftSymmetricPreLieAlgebra.lean`](lean/LeftSymmetricPreLieAlgebra.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kobiljon Abdurasulov, Nigora Daukeyeva, and Azamat Saydaliyev ([arXiv:2612.03379](https://arxiv.org/abs/2612.03379), *The geometric classification of left-symmetric algebras and superalgebras*) classify low-dimensional left-symmetric (pre-Lie) algebras and superalgebras geometrically.

## Our Verified Contribution

1. **Universal Pre-Lie Lie-Admissibility Theorem (Left-Symmetry `(x,y,z) = (y,x,z)` -> Commutator Jacobi Identity = 0), Universal 2D Non-Associative Pre-Lie Identity Over All `x, y, z in Z^2` & Zero-Axiom `[]` Strict Non-Associativity & `aff(1)` Commutator Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively a genuine non-associative pre-Lie structure on `aff(1)`.
2. **Exhaustive 8-Triple Basis Check, General Rational Vector Pre-Lie & Commutator Jacobi Audit (Python `0/0/0`):** certifies exact left-symmetry and non-zero associator `(-1, 0)`.
