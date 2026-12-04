# Sweep #4910 — A node-based uniform strain virtual element method for non-Newtonian Stokes flow simulations: Constructive Lean 4 Universal Discrete Stokes Incompressibility Balance proving integer boundary inflow `fIn` balanced by split outflow channels `fOut1 + fOut2 = fIn` satisfies exact divergence cancellation `(fIn : Int) - (fOut1 : Int) - (fOut2 : Int) = 0 ∧ fOut1 <= fIn` (`arXiv:2612.04800`)

- **Date (UTC):** 2026-12-04T18:59:13Z
- **Original author(s):** Edgardo Olate-Sanzana, Alejandro Ortiz-Bernardin, Edoardo Artioli ([arXiv:2612.04800](https://arxiv.org/abs/2612.04800))
- **Contribution:** `contributions/2026-12-04_vem-stokes-strain-lean` (#4764)
- **Verification:** Python `0/0/0` (`adaf0d9758ed3d7a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Discrete Stokes Incompressibility Balance proving integer boundary inflow `fIn` balanced by split outflow channels `fOut1 + fOut2 = fIn` satisfies exact divergence cancellation `(fIn : Int) - (fOut1 : Int) - (fOut2 : Int) = 0 ∧ fOut1 <= fIn` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Node-Based Uniform-Strain VEM Non-Newtonian Stokes Incompressibility Balance) (`0/0/0`):** exact arithmetic audit (`adaf0d9758ed3d7a`).
