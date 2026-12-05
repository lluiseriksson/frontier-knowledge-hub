# Sweep #6772 — Robustness and Performance of Linear Solvers for Cardiovascular Fluid-Structure Interaction Simulations: Constructive Lean 4 Universal Monolithic FSI Block-System Partition proving combining `fluid` hemodynamic DOFs with `1 <= solid` vessel-wall DOFs (`fluid + solid = tot`) satisfies `fluid < tot` and exact solid-block size `tot - fluid = solid`. (`arXiv:2611.38580`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Zheyi Chu, Chi Zhu ([arXiv:2611.38580](https://arxiv.org/abs/2611.38580))
- **Contribution:** `contributions/2026-12-04_cardio-fsi-solv-lean` (#6511)
- **Verification:** Python `0/0/0` (`33ce4e6a3934b658`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Monolithic FSI Block-System Partition proving combining `fluid` hemodynamic DOFs with `1 <= solid` vessel-wall DOFs (`fluid + solid = tot`) satisfies `fluid < tot` and exact solid-block size `tot - fluid = solid`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Monolithic Cardiovascular FSI Fluid-Solid Degree-of-Freedom Conservation) (`0/0/0`):** exact arithmetic audit (`33ce4e6a3934b658`).
