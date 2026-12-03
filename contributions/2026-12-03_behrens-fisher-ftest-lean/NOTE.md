# High-Dimensional Two-Sample Behrens--Fisher F-Test: Constructive Lean 4 Universal List-Induction Ridge-Weighted Chi-Square Quadratic-Form Nonnegativity, F-Ratio Scale Invariance & Zero-Axiom [] Kernel

- **Original Paper:** Pengfei Wang, [arXiv:2612.01697](https://arxiv.org/abs/2612.01697)
- **Date (UTC):** 2026-12-03T15:43:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`293d5b2de2c91204`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_behrens_fisher_ftest.py`](src/verify_behrens_fisher_ftest.py), [`lean/BehrensFisherFtest.lean`](lean/BehrensFisherFtest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengfei Wang ([arXiv:2612.01697](https://arxiv.org/abs/2612.01697), *A covariance-weighted F-type test for the high-dimensional two-sample Behrens-Fisher problem*) proposes a ridge-weighted F-test whose numerator and denominator are independent weighted sums of chi-square variables under the null.

## Our Verified Contribution

1. **Universal List-Induction Ridge-Weighted Chi-Square Quadratic-Form Nonnegativity (`(∀ (w, z) ∈ xs, 0 <= w) -> 0 <= sum w*z^2`), Universal `F`-Ratio Scale Invariance (`(s*qn)*qd = qn*(s*qd)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves quadratic nonnegativity and scale invariance.
2. **Exact-Q 4-Mode Ridge-Weighted `F`-Statistic & Scale-Invariance Audit (Python `0/0/0`):** checks exact rational `F`-ratio invariance.
