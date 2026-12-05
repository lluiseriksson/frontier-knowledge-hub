# CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis: Constructive Lean 4 Universal Supercell Atom Partition proving expanding a primitive basis `prim` by `1 <= rep` periodic image atoms (`prim + rep = tot`) strictly enlarges rendered atoms `prim < tot` with `tot - prim = rep`.

- **Original Paper:** Abhijith S. Parackal, Oscar Bulancea-Lindvall, Henricus R. A. ten Eikelder et al., [arXiv:2611.41613](https://arxiv.org/abs/2611.41613)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`325753cd81cb5de4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crysviz_web.py`](src/verify_crysviz_web.py), [`lean/CrysvizWeb.lean`](lean/CrysvizWeb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abhijith S. Parackal, Oscar Bulancea-Lindvall, Henricus R. A. ten Eikelder et al. ([arXiv:2611.41613](https://arxiv.org/abs/2611.41613), *CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis*) study CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis.

## Our Verified Contribution

1. **Universal Supercell Atom Partition proving expanding a primitive basis `prim` by `1 <= rep` periodic image atoms (`prim + rep = tot`) strictly enlarges rendered atoms `prim < tot` with `tot - prim = rep`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CrysViz Supercell-vs-Primitive-Cell Atom-Replication Conservation) (Python `0/0/0`, `325753cd81cb5de4`):** exact-Q/integer verification.
