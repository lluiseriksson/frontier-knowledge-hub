# Critical Reynolds Number of Plane Poiseuille Flow: Constructive Lean 4 Universal Laminar Profile Symmetry/No-Slip/Positivity, Clamped Orr-Sommerfeld Mode Nonnegativity & Zero-Axiom [] Biharmonic Rayleigh 21/2 Kernel

- **Original Paper:** Stephen J. Walters, Andrew P. Bassom, [arXiv:2612.03003](https://arxiv.org/abs/2612.03003)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`442f5044f8143f0e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_plane_poiseuille_reynolds.py`](src/verify_plane_poiseuille_reynolds.py), [`lean/PlanePoiseuilleReynolds.lean`](lean/PlanePoiseuilleReynolds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stephen J. Walters and Andrew P. Bassom ([arXiv:2612.03003](https://arxiv.org/abs/2612.03003), *The critical Reynolds number of plane Poiseuille flow: existence, rigorous enclosure, and spectral stability below it*) prove existence, rigorous enclosure, and subcritical spectral stability for the critical Reynolds number of plane Poiseuille flow.

## Our Verified Contribution

1. **Universal Plane-Poiseuille Symmetry, No-Slip & Interior Positivity on `[-R, R]`, Universal Clamped Orr-Sommerfeld Mode Nonnegativity & Zero-Axiom `[]` Moments/Biharmonic Rayleigh `21/2` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `U_R(-y) = U_R(y)`, `U_R(+-R) = 0`, and `U_R(y) >= 0` on `[-R, R]`, proves `(1 - y^2)^2 >= 0`, and certifies exact biharmonic dissipation ratio `D_v / E_v = 21/2` with zero axioms.
2. **Exact Polynomial Integration of Poiseuille Moments (`U_mean = 2/3, E_mean = 8/15, D_mean = 4/3`) & Orr-Sommerfeld Clamped Biharmonic Integration-by-Parts Audit (Python `0/0/0`):** certifies exact rational dissipation `128/5` and energy `256/105`.
