# Equivariant NN-Augmented Polarizable Water Force Fields: Constructive Lean 4 Universal Induced-Dipole Variational Optimality & 2 Zero-Axiom [] Quaternion SO(3) Orthogonality & Dipole-Energy Invariance Kernels

- **Original Paper:** Anoop Ajaya Kumar Nair, Moritz Sallermann, Magnus Andreas Hilduberg Christiansen, Hannes Jonsson & Elvar Orn Jonsson, [arXiv:2612.00567](https://arxiv.org/abs/2612.00567)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68f2fd86266b40e9`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_equivariant_polarizable_water.py`](src/verify_equivariant_polarizable_water.py), [`lean/EquivariantPolarizableWater.lean`](lean/EquivariantPolarizableWater.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anoop Ajaya Kumar Nair, Moritz Sallermann, Magnus Andreas Hilduberg Christiansen, Hannes Jonsson, and Elvar Orn Jonsson ([arXiv:2612.00567](https://arxiv.org/abs/2612.00567), *Equivariant Neural Network-Augmented Polarizable Force Fields for Solvent Simulations: Water as an Example*) combine long-range self-consistent electrostatic polarization with `SO(3)`-equivariant ML potentials for water.

## Our Verified Contribution

1. **Universal Induced-Dipole Variational Optimality & 2 Zero-Axiom `[]` Quaternion `SO(3, Q)` Orthogonality & Dipole-Energy Invariance Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal exact self-consistent induced-dipole variational theorem `U(mu*) = -(mu*)^T E` and `U(mu* + delta) = U(mu*) + delta^T A delta` whenever `A * mu* = E`; (b) **ZERO-AXIOM `[]`** exact `SO(3, Q)` orthogonality `R^T R = N^2 I_3` and `det(R) = +N^3` for integer quaternion rotations `q = (1,1,1,1)` and `q = (2,1,-1,2)`; and (c) **ZERO-AXIOM `[]`** exact rotational invariance `(R mu)^T (R E) = N^2 * mu^T E` of electrostatic dipole coupling.
2. **Exact 6x6 Polarizable Water-Dimer Self-Consistent Solve & 4-Quaternion `SO(3)` Equivariance Audit (Python `0/0/0`):** Solves `A * mu* = E` exactly over `Q`, verifies variational optimality across 3 perturbations, and certifies exact `mu_rot == R * mu*` and `U_pol' == U_pol` under 4 rational `SO(3)` rotations.
