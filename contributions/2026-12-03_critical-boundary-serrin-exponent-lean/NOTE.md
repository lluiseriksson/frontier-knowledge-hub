# Isolated Boundary Singularities for Critical Semilinear Elliptic Inequalities: Constructive Lean 4 Universal All-Dimension Serrin Hierarchy 1 < (N+1)/(N-1) < N/(N-2) < (N+2)/(N-2) (Exact Gap Numerator 2) & Poisson Scaling alpha = N - 1

- **Original Paper:** Yaru Dong, Shiguang Ma, [arXiv:2612.04052](https://arxiv.org/abs/2612.04052)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`715b4e366851eacb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_critical_boundary_serrin_exponent.py`](src/verify_critical_boundary_serrin_exponent.py), [`lean/CriticalBoundarySerrinExponent.lean`](lean/CriticalBoundarySerrinExponent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaru Dong and Shiguang Ma ([arXiv:2612.04052](https://arxiv.org/abs/2612.04052), *Isolated Boundary Singularities for a Critical Semilinear Elliptic Inequality*) classify asymptotic profiles near isolated boundary singularities of `0 <= -Delta u <= u^{(N+1)/(N-1)}` in the half-space `R^N_+`.

## Our Verified Contribution

1. **Universal All-Dimension `N >= 3` Critical Exponent Hierarchy `1 < (N+1)/(N-1) < N/(N-2) < (N+2)/(N-2)` (via Exact Identity `N*(N-1) - (N+1)*(N-2) = 2`), Universal Poisson Singularity Scaling `alpha = N - 1` & Zero-Axiom `[]` `N = 3..6` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why the boundary Serrin exponent sits strictly below the interior Serrin and Sobolev critical exponents in every dimension `N >= 3`.
2. **`N = 3..12` Critical Exponent Hierarchy, Exact Gap `2/((N-1)(N-2))` & Poisson Scaling Balance Audit (Python `0/0/0`):** certifies exact rational exponent gaps and scaling dimensions.
