# Sweep #7323 — Data-driven assessment of spectral modes in restricted Boltzmann machines for magnetization reconstruction: Constructive Lean 4 Universal RBM SVD-Mode Partition proving total singular modes `tot` of an RBM weight matrix split into magnetization-encoding outlier modes `1 <= nDom` and Marchenko-Pastur noise bulk `nBlk` (`nDom + nBlk = tot`) satisfies `nBlk < tot` and `tot - nDom = nBlk`. (`arXiv:2611.37433`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Diego García Venegas, Joaquín Peralta, Claudia Loyola et al. ([arXiv:2611.37433](https://arxiv.org/abs/2611.37433))
- **Contribution:** `contributions/2026-12-04_rbm-spec-mag-lean` (#7061)
- **Verification:** Python `0/0/0` (`5093c7eb010318f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal RBM SVD-Mode Partition proving total singular modes `tot` of an RBM weight matrix split into magnetization-encoding outlier modes `1 <= nDom` and Marchenko-Pastur noise bulk `nBlk` (`nDom + nBlk = tot`) satisfies `nBlk < tot` and `tot - nDom = nBlk`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Restricted-Boltzmann-Machine Weight-Matrix Dominant-vs-Bulk Spectral-Mode Split) (`0/0/0`):** exact arithmetic audit (`5093c7eb010318f5`).
