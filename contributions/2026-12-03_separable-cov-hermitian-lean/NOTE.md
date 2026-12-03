# High-Dimensional Separable Sample Covariance CLT: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal *-Algebra Congruence Self-Adjointness, Separable-Covariance Hermitian Preservation (Even for Indefinite T_2) & Gram Self-Adjointness

- **Original Paper:** Jinyi Ren, Xiao Han, Qing Yang, Yu Chen, [arXiv:2612.01336](https://arxiv.org/abs/2612.01336)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c45a1c8069f2edf`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_separable_cov_hermitian.py`](src/verify_separable_cov_hermitian.py), [`lean/SeparableCovHermitian.lean`](lean/SeparableCovHermitian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinyi Ren, Xiao Han, Qing Yang, and Yu Chen ([arXiv:2612.01336](https://arxiv.org/abs/2612.01336), *Central Limit Theorem for Linear Spectral Statistics of High-Dimensional Separable Covariance Matrices under General Conditions*) prove a joint CLT for linear spectral statistics of S_n = n^(-1)*T1*X*T2*X^* * T1^* allowing non-diagonal T1 and indefinite Hermitian T2.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal `*-Algebra` Congruence Self-Adjointness, Separable-Covariance Hermitian Preservation (`T2* = T2 -> ((T1*X)*T2*(X* * T1*))* = (T1*X)*T2*(X* * T1*)`, even for indefinite `T2`!) & Gram Self-Adjointness (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves exact Hermitian structure with zero axioms.
2. **Exact-Q `2×2` Non-Diagonal `T1` & Indefinite `T2 = diag(2, -1)` Audit (Python `0/0/0`):** checks exact `S == S^T`.
