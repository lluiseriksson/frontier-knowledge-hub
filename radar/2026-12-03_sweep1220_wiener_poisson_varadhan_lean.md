# Sweep #1220 — Varadhan Estimates for Wiener--Poisson Functionals: Constructive Lean 4 Universal 2x2 Malliavin Covariance Sylvester Positive-Definiteness a*(a*x^2 + 2*b*x*y + c*y^2) = (a*x + b*y)^2 + det*y^2 >= 0, LDP Rate Coincidence & Zero-Axiom [] Kernel (`arXiv:2612.03277`)

- **Date (UTC):** 2026-12-03T15:43:19Z
- **Original author(s):** Hua Zhang ([arXiv:2612.03277](https://arxiv.org/abs/2612.03277))
- **Contribution:** `contributions/2026-12-03_wiener-poisson-varadhan-lean` (#1173)
- **Verification:** Python `0/0/0` (`c8c00404cff18ccc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2x2 Malliavin Covariance Sylvester PD & Varadhan LDP Rate Coincidence (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact nondegeneracy.
  - **Exact-Q Malliavin Covariance Audit (`0/0/0`):** verifies `det = 11/4 > 0` and positive quadratic forms.
