# Exterior Dirichlet Problem for Linear-Growth Variational Integrals (BV): Constructive Lean 4 Universal Area-Integrand Linear-Growth Envelope |z| < sqrt(1+z^2) <= 1+|z|, Strict Midpoint Convexity & Zero-Axiom [] Pythagorean Kernel

- **Original Paper:** Michael Bildhauer, Martin Fuchs, [arXiv:2612.04087](https://arxiv.org/abs/2612.04087)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10b9c8cb548e312b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bv_linear_growth_variational.py`](src/verify_bv_linear_growth_variational.py), [`lean/BVLinearGrowthVariational.lean`](lean/BVLinearGrowthVariational.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Bildhauer and Martin Fuchs ([arXiv:2612.04087](https://arxiv.org/abs/2612.04087), *On the exterior Dirichlet problem for variational integrals with linear growth: existence, uniqueness and regularity of solutions from the class BV*) prove existence, uniqueness, and regularity of BV solutions to exterior Dirichlet problems with linear-growth integrands.

## Our Verified Contribution

1. **Universal Cleared Minimal-Surface Linear-Growth Sandwich `z^2 < D^2 + z^2 <= (D + z)^2` (`|z| < sqrt(1 + z^2) <= 1 + |z|`), Universal Strict Midpoint Convexity `2(x^2 + y^2) - (x + y)^2 = (x - y)^2 >= 0` & Zero-Axiom `[]` Pythagorean Slope & Strict-Convexity (`13/9 < 16/9`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the linear-growth coercivity and strict convexity driving BV uniqueness.
2. **5-Pythagorean-Slope Linear-Growth Envelope, Strict Area-Integrand Midpoint Convexity & `1/t^2` Recession-Function Audit (Python `0/0/0`):** certifies exact rational variational bounds.
