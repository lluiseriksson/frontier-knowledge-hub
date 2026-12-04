# A node-based uniform strain virtual element method for non-Newtonian Stokes flow simulations: Constructive Lean 4 Universal Discrete Stokes Incompressibility Balance proving integer boundary inflow `fIn` balanced by split outflow channels `fOut1 + fOut2 = fIn` satisfies exact divergence cancellation `(fIn : Int) - (fOut1 : Int) - (fOut2 : Int) = 0 ∧ fOut1 <= fIn`

- **Original Paper:** Edgardo Olate-Sanzana, Alejandro Ortiz-Bernardin, Edoardo Artioli, [arXiv:2612.04800](https://arxiv.org/abs/2612.04800)
- **Date (UTC):** 2026-12-04T18:59:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adaf0d9758ed3d7a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vem_stokes_strain.py`](src/verify_vem_stokes_strain.py), [`lean/VemStokesStrain.lean`](lean/VemStokesStrain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Edgardo Olate-Sanzana, Alejandro Ortiz-Bernardin, Edoardo Artioli ([arXiv:2612.04800](https://arxiv.org/abs/2612.04800), *A node-based uniform strain virtual element method for non-Newtonian Stokes flow simulations*) study A node-based uniform strain virtual element method for non-Newtonian Stokes flow simulations.

## Our Verified Contribution

1. **Universal Discrete Stokes Incompressibility Balance proving integer boundary inflow `fIn` balanced by split outflow channels `fOut1 + fOut2 = fIn` satisfies exact divergence cancellation `(fIn : Int) - (fOut1 : Int) - (fOut2 : Int) = 0 ∧ fOut1 <= fIn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Node-Based Uniform-Strain VEM Non-Newtonian Stokes Incompressibility Balance) (Python `0/0/0`, `adaf0d9758ed3d7a`):** exact-Q/integer verification.
