# Transport coefficients from equilibrium thermodynamics: a unified formulation tested on the Lennard-Jones fluid: Constructive Lean 4 Universal Viscosity Decomposition proving Lennard-Jones total transport viscosity `vTot` decomposed into ideal-gas kinetic part `vKin` and dense-fluid potential-interaction part `1 <= vPot` (`vKin + vPot = vTot`) satisfies `vKin < vTot` and `vTot - vKin = vPot`.

- **Original Paper:** M. Hoyuelos, [arXiv:2611.37606](https://arxiv.org/abs/2611.37606)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eab0aa0e71bf1ce7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lj_eq_transp.py`](src/verify_lj_eq_transp.py), [`lean/LjEqTransp.lean`](lean/LjEqTransp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Hoyuelos ([arXiv:2611.37606](https://arxiv.org/abs/2611.37606), *Transport coefficients from equilibrium thermodynamics: a unified formulation tested on the Lennard-Jones fluid*) study Transport coefficients from equilibrium thermodynamics: a unified formulation tested on the Lennard-Jones fluid.

## Our Verified Contribution

1. **Universal Viscosity Decomposition proving Lennard-Jones total transport viscosity `vTot` decomposed into ideal-gas kinetic part `vKin` and dense-fluid potential-interaction part `1 <= vPot` (`vKin + vPot = vTot`) satisfies `vKin < vTot` and `vTot - vKin = vPot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lennard-Jones Fluid Equilibrium-Thermodynamic Shear-Viscosity Kinetic-Potential Split) (Python `0/0/0`, `eab0aa0e71bf1ce7`):** exact-Q/integer verification.
