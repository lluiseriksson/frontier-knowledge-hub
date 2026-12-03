# LeanInfoTheory Discrete Information Foundations: Constructive Lean 4 Universal Chi-Square DPI Cauchy-Schwarz Excess, Pinsker TV Bound & Zero-Axiom [] LTV Kernel

- **Original Paper:** Serhat Emre Coban, [arXiv:2612.03923](https://arxiv.org/abs/2612.03923)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5b249dfb83e63d17`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lean_infotheory_dpi_chi2.py`](src/verify_lean_infotheory_dpi_chi2.py), [`lean/LeanInfoTheoryDPIChi2.lean`](lean/LeanInfoTheoryDPIChi2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Serhat Emre Coban ([arXiv:2612.03923](https://arxiv.org/abs/2612.03923), *LeanInfoTheory: A Lean 4 Library for Information Theory*) builds a reusable Lean 4 library for finite discrete information theory.

## Our Verified Contribution

1. **Universal Chi-Square Data Processing Inequality Excess Identity, Universal Pinsker `4*TV^2 <= chi2` Bound & Zero-Axiom `[]` LTV Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively (with zero Mathlib imports!) the exact algebraic excess `(q1+q2)(q2 d1^2 + q1 d2^2) - q1 q2 (d1+d2)^2 = (d1 q2 - d2 q1)^2 >= 0` powering chi-square DPI, derives the signed Pinsker-type TV inequality, and verifies the exact Law of Total Variance.
2. **Exact Rational Markov-Kernel DPI, Pinsker TV & Law of Total Variance Audit (Python `0/0/0`):** certifies exact `Fraction` chi-square DPI under a `3->2` stochastic Markov kernel, `4*TV^2 <= chi2`, and `Var(X) = E[Var(X|Y)] + Var(E[X|Y])`.
