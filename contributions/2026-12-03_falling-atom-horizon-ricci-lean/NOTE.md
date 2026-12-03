# Horizon Geometry from Oriented Falling-Atom Photon Counts: Constructive Lean 4 Universal Fixed-Frequency Transmission Cancellation, Universal Two-Frequency Horizon Ricci-Scalar Uniqueness & Zero-Axiom [] Horizon Kernel

- **Original Paper:** A. A. Araújo Filho, N. Heidari, P. H. M. Barros, [arXiv:2612.04160](https://arxiv.org/abs/2612.04160)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`613c38660e3d4527`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_falling_atom_horizon_ricci.py`](src/verify_falling_atom_horizon_ricci.py), [`lean/FallingAtomHorizonRicci.lean`](lean/FallingAtomHorizonRicci.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. A. Araújo Filho, N. Heidari, and P. H. M. Barros ([arXiv:2612.04160](https://arxiv.org/abs/2612.04160), *Horizon geometry from the photon counts of an oriented falling atom*) show that fixed-frequency transmission cancels from radial/transverse dipole ratios and two frequencies recover the horizon Ricci scalar.

## Our Verified Contribution

1. **Universal Fixed-Frequency Transmission Cancellation (`T > 0 -> ((T*A1)*(T*B2) = (T*A2)*(T*B1) <-> A1*B2 = A2*B1)`), Universal Two-Frequency Horizon-Curvature Uniqueness (`w1 != w2` uniquely recovers `(c0, c1)`) & Zero-Axiom `[]` Horizon Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively transmission invariance and two-frequency curvature identifiability.
2. **Transmission Cancellation (`11/7`), Exact Two-Frequency Curvature Inversion & `2*kappa*R0 = 1/5 < 2/5` Audit (Python `0/0/0`):** certifies exact rational horizon reconstruction.
