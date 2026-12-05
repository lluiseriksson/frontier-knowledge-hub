# Sweep #6401 — High-Precision Finite Element Computation of Feynman Integrals: Constructive Lean 4 Universal p-Refinement Accuracy Gain proving for mesh refinement factor `2 <= invH`, cubic-element error-suppression factor `invH^3` strictly outperforms quadratic `invH^2` (`invH * invH < invH * invH * invH`) with `8 <= invH^3`. (`arXiv:2612.05595`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Xiang Chen, Hantian Zhang ([arXiv:2612.05595](https://arxiv.org/abs/2612.05595))
- **Contribution:** `contributions/2026-12-04_fem-feyn-int-lean` (#6188)
- **Verification:** Python `0/0/0` (`a6e97be22d7734f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal p-Refinement Accuracy Gain proving for mesh refinement factor `2 <= invH`, cubic-element error-suppression factor `invH^3` strictly outperforms quadratic `invH^2` (`invH * invH < invH * invH * invH`) with `8 <= invH^3`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (High-Order Finite-Element Feynman-Integral Mesh Convergence Dominance) (`0/0/0`):** exact arithmetic audit (`a6e97be22d7734f9`).
