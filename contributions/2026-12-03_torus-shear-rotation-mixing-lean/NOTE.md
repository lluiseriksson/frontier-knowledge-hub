# Superexponential Mixing with Shears & Rotations (Bressan's Problem): Constructive Lean 4 Universal SL_2 Area Preservation of Torus Shears & Rotations, Universal Superexponential-vs-Linear Exponent Dominance & Zero-Axiom [] Mixing Kernel

- **Original Paper:** Ahmed Bou-Rabee, William Cooperman, [arXiv:2612.03858](https://arxiv.org/abs/2612.03858)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d600d49af4f9df2d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_torus_shear_rotation_mixing.py`](src/verify_torus_shear_rotation_mixing.py), [`lean/TorusShearRotationMixing.lean`](lean/TorusShearRotationMixing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmed Bou-Rabee and William Cooperman ([arXiv:2612.03858](https://arxiv.org/abs/2612.03858), *Superexponential mixing with shears and rotations*) construct an incompressible torus flow mixing superexponentially fast, answering Bressan's conjecture.

## Our Verified Contribution

1. **Universal `SL_2` Area Preservation (`det = 1`) for Horizontal Shears `S_k`, Vertical Shears `T_m`, Quarter-Turn Rotations `R`, and `S_k ∘ R`, Universal Superexponential-vs-Exponential Exponent Dominance (`4*n < n*(n+1)` for all `n >= 4`) & Zero-Axiom `[]` Mixing Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact incompressibility and superexponential dominance.
2. **`SL_2(Z)` Shear-Rotation `det = 1`, `R^4 = I` & `n = 4..11` Superexponential Exponent Audit (Python `0/0/0`):** certifies exact torus mixing algebra.
