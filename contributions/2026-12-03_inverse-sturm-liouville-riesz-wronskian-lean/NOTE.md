# Riesz Bases & Inverse Sturm-Liouville Problems: Constructive Lean 4 Universal Discrete Wronskian Conservation, Riesz Frame Bounds & Zero-Axiom [] Lagrange-Green Kernel

- **Original Paper:** Juan D. Cardona-Gutierrez, Vladislav V. Kravchenko & Sergii M. Torba, [arXiv:2612.04262](https://arxiv.org/abs/2612.04262)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e60f0ffa6b11c69e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_inverse_sturm_liouville_riesz.py`](src/verify_inverse_sturm_liouville_riesz.py), [`lean/InverseSturmLiouvilleRiesz.lean`](lean/InverseSturmLiouvilleRiesz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan D. Cardona-Gutierrez, Vladislav V. Kravchenko, and Sergii M. Torba ([arXiv:2612.04262](https://arxiv.org/abs/2612.04262), *Riesz Bases of Piecewise Trigonometric Functions and Inverse Sturm-Liouville Problems*) prove Riesz-basis completeness of piecewise trigonometric systems matched at any interior splitting point to recover Sturm-Liouville potentials.

## Our Verified Contribution

1. **Universal Discrete Sturm-Liouville Wronskian Conservation `W_1 = W_0`, Universal Riesz Frame Bounds `3||c||^2 <= c^T G c <= 7||c||^2` & Zero-Axiom `[]` Lagrange-Green Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that ANY site coefficient `c = 2 + q_n - lam` preserves the discrete Wronskian identically, proves universal Riesz frame bounds for non-orthogonal Gram matrix `[[5,2],[2,5]]`, and certifies the exact Lagrange-Green step with zero axioms.
2. **Exact 9-Site Non-Constant Potential Wronskian, Lagrange-Green Orthogonality & 121-Point Riesz Frame Audit (Python `0/0/0`):** verifies exact rational conservation `W_n = -1`, `(lam1 - lam2)*sum u_n w_n = W_N - W_0`, and trace potential sum.
