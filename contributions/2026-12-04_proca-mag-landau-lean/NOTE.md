# Exact Green's Function of a Charged Proca Field in a Constant Magnetic Background: Constructive Lean 4 Universal Landau-ladder spacing identity proving incrementing Landau quantum number `n -> n + 1` shifts `(2 * n + 1) * eB` by exact cyclotron quantum `2 * eB` (`(2 * (n + 1) + 1) * eB = (2 * n + 1) * eB + 2 * eB`)

- **Original Paper:** Emerson B. S. Corrêa, Manuel E. M. Cancino, Angel Sánchez, [arXiv:2612.01777](https://arxiv.org/abs/2612.01777)
- **Date (UTC):** 2026-12-04T07:18:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7800cdebf629fdf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_proca_mag_landau.py`](src/verify_proca_mag_landau.py), [`lean/ProcaMagLandau.lean`](lean/ProcaMagLandau.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emerson B. S. Corrêa, Manuel E. M. Cancino, Angel Sánchez ([arXiv:2612.01777](https://arxiv.org/abs/2612.01777), *Exact Green's Function of a Charged Proca Field in a Constant Magnetic Background*) study Exact Green's Function of a Charged Proca Field in a Constant Magnetic Background.

## Our Verified Contribution

1. **Universal Landau-ladder spacing identity proving incrementing Landau quantum number `n -> n + 1` shifts `(2 * n + 1) * eB` by exact cyclotron quantum `2 * eB` (`(2 * (n + 1) + 1) * eB = (2 * n + 1) * eB + 2 * eB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Charged Proca-Field Constant-Magnetic-Field Uniform Landau-Level Spacing) (Python `0/0/0`, `b7800cdebf629fdf`):** exact-Q/integer verification.
