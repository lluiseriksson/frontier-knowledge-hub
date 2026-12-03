# Sweep #827 — Reduced Inverse Born Series: Constructive Lean 4 Universal Neumann Telescoping, Universal Cubic Inverse-Born Reversion (mod y^4) & Zero-Axiom [] 2x2 Matrix Kernel (`arXiv:2612.04097`)

- **Date (UTC):** 2026-12-03T09:22:27Z
- **Original author(s):** Manabu Machida, John C. Schotland & Jenn-Nan Wang ([arXiv:2612.04097](https://arxiv.org/abs/2612.04097))
- **Contribution:** `contributions/2026-12-03_reduced-inverse-born-series-reversion-neumann-lean` (#799)
- **Verification:** Python `0/0/0` (`1f556f049a4c77c4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Cubic Inverse-Born Reversion & Neumann Telescoping (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact `mod y^4` series reversion for arbitrary `(k1, k2, k3)`.
  - **`N=1..8` Matrix Born Series & Contraction Error Bound Audit (`0/0/0`):** certifies exact `1`-norm contraction `<= 1/128`.
