# Sweep #701 — Failure of Subcritical Liouville Property for Lane-Emden on Z^d: Constructive Lean 4 All-d >= 3 Serrin/Sobolev Hierarchy, Discrete Minimum Principle & Edge Dirichlet PSD (`arXiv:2612.03397`)

- **Date (UTC):** 2026-12-03T05:43:59Z
- **Original author(s):** Nicolas Garay & Jorge Novoa ([arXiv:2612.03397](https://arxiv.org/abs/2612.03397))
- **Contribution:** `contributions/2026-12-03_discrete-lane-emden-zd-serrin-sobolev-and-min-principle-lean` (#683)
- **Verification:** Python `0/0/0` (`3f0af8ca1bb2df8a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **All-`d >= 3` Serrin/Sobolev Hierarchy, Discrete Minimum Principle & Dirichlet PSD (Lean 4 `3/3`, `0 Classical.choice`):** proves `1 < p_S < p_c <= 5`, strict decrease in `d`, no interior local minimum for `-Delta u > 0`, and edge PSD.
  - **`d = 3..30` Exponent & 3D Lattice `[0..2]^3` Dirichlet Form Audit (`0/0/0`):** checks 28 dimensions and 10 exact rational fields on 27-vertex, 54-edge cubic grid.
