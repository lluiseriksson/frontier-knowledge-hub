# Sweep #407 — Uniform Noise Minimises Maximal Leakage (Hartley-Type Law): Constructive Lean 4 Discrete Peak-Moment Inequality (lem:peak) & L >= 1 + l/(4c) Bound (`arXiv:2612.01399`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Joonas Pääkkönen ([arXiv:2612.01399](https://arxiv.org/abs/2612.01399))
- **Contribution:** `contributions/2026-12-02_uniform-noise-maximal-leakage-hartley-law-peak-moment-lean` (#390)
- **Verification:** Python `0/0/0` (`97b468bfaa710d78`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves pointwise nonnegativity `(|y|-b)(f(y)-g(y)) >= 0`, the discrete Peak-Moment inequality over arbitrary finite step densities (`lem:peak`), the Hartley-type lower bound `L >= 1 + l/(4c)` (`thm:main`), and zero-axiom comparisons beating Triangular, Laplace, and Gaussian under `L_1` and `L_2` budgets.
  - **Exact Pure-`Q` Step-Density Audit:** certifies exact equality for `U[-2c, 2c]` and strict positive excess (`1`, `1/4`, `1/12`) for bimodal, asymmetric, and unimodal non-uniform step laws.
