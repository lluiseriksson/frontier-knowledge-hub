# Sweep #6691 — A generalized ghost cell boundary model for incompressible SPH: Constructive Lean 4 Universal ISPH Fluid-Ghost Particle Conservation proving augmenting `fluid` interior particles with `1 <= ghost` boundary ghost particles (`fluid + ghost = tot`) yields `fluid < tot` and `tot - fluid = ghost`. (`arXiv:2611.41376`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Hiroyuki Omura, Takayuki Tsunemi, Shunhua Chen et al. ([arXiv:2611.41376](https://arxiv.org/abs/2611.41376))
- **Contribution:** `contributions/2026-12-04_ghost-cell-isph-lean` (#6430)
- **Verification:** Python `0/0/0` (`46fefbe932d2becc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ISPH Fluid-Ghost Particle Conservation proving augmenting `fluid` interior particles with `1 <= ghost` boundary ghost particles (`fluid + ghost = tot`) yields `fluid < tot` and `tot - fluid = ghost`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Generalized Ghost-Cell Incompressible-SPH Particle-Budget Conservation) (`0/0/0`):** exact arithmetic audit (`46fefbe932d2becc`).
