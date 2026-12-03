# Contour-Integral Quantum Algorithm for Nonlinear Dynamics: Constructive Lean 4 Universal Carleman Power-Rule Linearization, Block-Trace Law & Zero-Axiom [] 4-Point Discrete Cauchy Contour Kernel

- **Original Paper:** Soumyadip Das, Mehul Pandita, Ugo Varetto, Jingbo B. Wang, [arXiv:2612.03850](https://arxiv.org/abs/2612.03850)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3130b4cccaa05ae4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_carleman_contour_quantum_nonlinear.py`](src/verify_carleman_contour_quantum_nonlinear.py), [`lean/CarlemanContourQuantumNonlinear.lean`](lean/CarlemanContourQuantumNonlinear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Soumyadip Das, Mehul Pandita, Ugo Varetto, and Jingbo B. Wang ([arXiv:2612.03850](https://arxiv.org/abs/2612.03850), *Contour-Integral Quantum Algorithm for Nonlinear Dynamics*) develop a contour-integral quantum algorithm for dissipative nonlinear differential equations via Carleman linearization.

## Our Verified Contribution

1. **Universal Carleman Power-Rule Bidiagonal Linearization Identity, Universal Carleman Trace Triangular Step & Zero-Axiom `[]` 4-Point Gaussian-Integer Discrete Cauchy Contour Quadrature Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(k u^{k-1})(-u + eps u^2) = -k u^k + (k eps) u^{k+1}`, proves `tr(A_Carl) = -N(N+1)/2`, and certifies exact 4-point contour orthogonality over `{1, i, -1, -i}` for `k = 0..7` with zero axioms.
2. **Order-5 Exact Carleman Matrix Exponential vs Logistic-ODE Taylor Matching & 12-Order Cauchy Contour Audit (Python `0/0/0`):** certifies exact coefficient-by-coefficient match through `t^5` and exact `det(A_Carl) = 720, tr = -21`.
