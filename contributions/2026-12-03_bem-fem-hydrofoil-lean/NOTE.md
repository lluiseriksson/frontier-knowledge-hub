# A partitioned BEM-FEM framework for fluid-structure interaction of flexible hydrofoils: Constructive Lean 4 Universal Surface-vs-Volume DOF Dominance (6*N^2 < N^3 for N >= 7) & Aitken Relaxation Fixed Point

- **Original Paper:** Luca Cattarossi, Max Firmbach, Matthias Mayr, Andrea Mola, Alexander Popp et al., [arXiv:2612.02124](https://arxiv.org/abs/2612.02124)
- **Date (UTC):** 2026-12-03T17:03:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b026eeca76176ae`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_bem_fem_hydrofoil.py`](src/verify_bem_fem_hydrofoil.py), [`lean/BemFemHydrofoil.lean`](lean/BemFemHydrofoil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luca Cattarossi, Max Firmbach, Matthias Mayr, Andrea Mola, Alexander Popp et al. ([arXiv:2612.02124](https://arxiv.org/abs/2612.02124), *A partitioned BEM-FEM framework for fluid-structure interaction of flexible hydrofoils*) couple a boundary-element potential-flow solver with structural FEM in a partitioned FSI framework for 3D flexible hydrofoils.

## Our Verified Contribution

1. **Universal Surface-vs-Volume DOF Dominance (6*N^2 < N^3 for N >= 7) & Aitken Relaxation Fixed Point (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Boundary-to-Volume DOF & Aitken Relaxation Audit (Python `0/0/0`, `8b026eeca76176ae`):** exact-Q/integer verification.
