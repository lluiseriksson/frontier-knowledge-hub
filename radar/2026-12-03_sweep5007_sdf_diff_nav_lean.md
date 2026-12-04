# Sweep #5007 — Learning Spatial Representations with Distance Fields for Diffusion-Based Local Navigation: Constructive Lean 4 Universal 1-Lipschitz SDF Step-Safety Bound proving that if current obstacle distance `dX` satisfies `rBot + step <= dX` and next-state SDF obeys 1-Lipschitz lower bound `dX - step <= dY`, then the robot stays collision-free `rBot <= dY` (`arXiv:2612.04982`)

- **Date (UTC):** 2026-12-04T18:59:53Z
- **Original author(s):** Eunjin Son, Sang Jun Lee ([arXiv:2612.04982](https://arxiv.org/abs/2612.04982))
- **Contribution:** `contributions/2026-12-04_sdf-diff-nav-lean` (#4861)
- **Verification:** Python `0/0/0` (`a116cfa3e2172143`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 1-Lipschitz SDF Step-Safety Bound proving that if current obstacle distance `dX` satisfies `rBot + step <= dX` and next-state SDF obeys 1-Lipschitz lower bound `dX - step <= dY`, then the robot stays collision-free `rBot <= dY` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Distance-Field Diffusion Navigation 1-Lipschitz Step-Safety Bound) (`0/0/0`):** exact arithmetic audit (`a116cfa3e2172143`).
