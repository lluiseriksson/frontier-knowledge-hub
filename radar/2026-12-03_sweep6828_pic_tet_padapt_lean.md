# Sweep #6828 — Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes: Constructive Lean 4 Universal p-Adaptive Tetrahedral Mesh Split proving partitioning `tot` tetrahedra into low-order `pLow` and refined high-order beam-region cells `1 <= pHi` (`pLow + pHi = tot`) satisfies `pLow < tot` and `tot - pLow = pHi`. (`arXiv:2611.37576`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Kim-Sophie Ellenberger, Tobias Ott, Lasse Voigt et al. ([arXiv:2611.37576](https://arxiv.org/abs/2611.37576))
- **Contribution:** `contributions/2026-12-04_pic-tet-padapt-lean` (#6567)
- **Verification:** Python `0/0/0` (`fe0f50ecf659aa1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal p-Adaptive Tetrahedral Mesh Split proving partitioning `tot` tetrahedra into low-order `pLow` and refined high-order beam-region cells `1 <= pHi` (`pLow + pHi = tot`) satisfies `pLow < tot` and `tot - pLow = pHi`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Ion-Optics Tetrahedral p-Adaptive PIC Mesh-Element Partition Identity) (`0/0/0`):** exact arithmetic audit (`fe0f50ecf659aa1f`).
