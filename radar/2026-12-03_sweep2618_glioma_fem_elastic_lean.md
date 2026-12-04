# Sweep #2618 — Finite Element Modeling of Gliomas from Multimodal MRI for Biomechanical Analysis: Constructive Lean 4 Universal linear-elastic strain-energy monotonicity proving stiffer tumor modulus (`e1 <= e2`) stores `>=` strain energy (`e1 * eps^2 <= e2 * eps^2`) and doubling strain quadruples stored energy (`e * (2*eps)^2 = 4 * (e * eps^2)`) (`arXiv:2612.04068`)

- **Date (UTC):** 2026-12-04T02:34:20Z
- **Original author(s):** Enamul H. Bhuiyan, Md Mazder Rahman ([arXiv:2612.04068](https://arxiv.org/abs/2612.04068))
- **Contribution:** `contributions/2026-12-03_glioma-fem-elastic-lean` (#2543)
- **Verification:** Python `0/0/0` (`328fe07b5c92d445`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal linear-elastic strain-energy monotonicity proving stiffer tumor modulus (`e1 <= e2`) stores `>=` strain energy (`e1 * eps^2 <= e2 * eps^2`) and doubling strain quadruples stored energy (`e * (2*eps)^2 = 4 * (e * eps^2)`) (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Glioma Biomechanical FEM Elastic Strain Energy Stiffness Monotonicity) (`0/0/0`):** exact arithmetic audit (`328fe07b5c92d445`).
