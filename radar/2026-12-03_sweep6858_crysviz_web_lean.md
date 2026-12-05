# Sweep #6858 — CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis: Constructive Lean 4 Universal Supercell Atom Partition proving expanding a primitive basis `prim` by `1 <= rep` periodic image atoms (`prim + rep = tot`) strictly enlarges rendered atoms `prim < tot` with `tot - prim = rep`. (`arXiv:2611.41613`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Abhijith S. Parackal, Oscar Bulancea-Lindvall, Henricus R. A. ten Eikelder et al. ([arXiv:2611.41613](https://arxiv.org/abs/2611.41613))
- **Contribution:** `contributions/2026-12-04_crysviz-web-lean` (#6597)
- **Verification:** Python `0/0/0` (`325753cd81cb5de4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Supercell Atom Partition proving expanding a primitive basis `prim` by `1 <= rep` periodic image atoms (`prim + rep = tot`) strictly enlarges rendered atoms `prim < tot` with `tot - prim = rep`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CrysViz Supercell-vs-Primitive-Cell Atom-Replication Conservation) (`0/0/0`):** exact arithmetic audit (`325753cd81cb5de4`).
