# Robustness and Performance of Linear Solvers for Cardiovascular Fluid-Structure Interaction Simulations: Constructive Lean 4 Universal Monolithic FSI Block-System Partition proving combining `fluid` hemodynamic DOFs with `1 <= solid` vessel-wall DOFs (`fluid + solid = tot`) satisfies `fluid < tot` and exact solid-block size `tot - fluid = solid`.

- **Original Paper:** Zheyi Chu, Chi Zhu, [arXiv:2611.38580](https://arxiv.org/abs/2611.38580)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`33ce4e6a3934b658`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cardio_fsi_solv.py`](src/verify_cardio_fsi_solv.py), [`lean/CardioFsiSolv.lean`](lean/CardioFsiSolv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheyi Chu, Chi Zhu ([arXiv:2611.38580](https://arxiv.org/abs/2611.38580), *Robustness and Performance of Linear Solvers for Cardiovascular Fluid-Structure Interaction Simulations*) study Robustness and Performance of Linear Solvers for Cardiovascular Fluid-Structure Interaction Simulations.

## Our Verified Contribution

1. **Universal Monolithic FSI Block-System Partition proving combining `fluid` hemodynamic DOFs with `1 <= solid` vessel-wall DOFs (`fluid + solid = tot`) satisfies `fluid < tot` and exact solid-block size `tot - fluid = solid`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Monolithic Cardiovascular FSI Fluid-Solid Degree-of-Freedom Conservation) (Python `0/0/0`, `33ce4e6a3934b658`):** exact-Q/integer verification.
