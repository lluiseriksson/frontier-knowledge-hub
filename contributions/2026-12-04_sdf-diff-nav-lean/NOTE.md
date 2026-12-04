# Learning Spatial Representations with Distance Fields for Diffusion-Based Local Navigation: Constructive Lean 4 Universal 1-Lipschitz SDF Step-Safety Bound proving that if current obstacle distance `dX` satisfies `rBot + step <= dX` and next-state SDF obeys 1-Lipschitz lower bound `dX - step <= dY`, then the robot stays collision-free `rBot <= dY`

- **Original Paper:** Eunjin Son, Sang Jun Lee, [arXiv:2612.04982](https://arxiv.org/abs/2612.04982)
- **Date (UTC):** 2026-12-04T18:59:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a116cfa3e2172143`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sdf_diff_nav.py`](src/verify_sdf_diff_nav.py), [`lean/SdfDiffNav.lean`](lean/SdfDiffNav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eunjin Son, Sang Jun Lee ([arXiv:2612.04982](https://arxiv.org/abs/2612.04982), *Learning Spatial Representations with Distance Fields for Diffusion-Based Local Navigation*) study Learning Spatial Representations with Distance Fields for Diffusion-Based Local Navigation.

## Our Verified Contribution

1. **Universal 1-Lipschitz SDF Step-Safety Bound proving that if current obstacle distance `dX` satisfies `rBot + step <= dX` and next-state SDF obeys 1-Lipschitz lower bound `dX - step <= dY`, then the robot stays collision-free `rBot <= dY` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distance-Field Diffusion Navigation 1-Lipschitz Step-Safety Bound) (Python `0/0/0`, `a116cfa3e2172143`):** exact-Q/integer verification.
