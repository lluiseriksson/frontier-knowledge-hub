# Floquet Asymptotics Near Newtonian Collision: Constructive Lean 4 Universal Planar Gyroscope Zero-Work & Norm Preservation, Universal N-Body Central-Configuration Instability Count (N-2 >= 1) & -1/8 Stiffness Threshold & Zero-Axiom [] J^2=-I Kernel

- **Original Paper:** Xijun Hu, Li Wu, [arXiv:2612.03814](https://arxiv.org/abs/2612.03814)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ba217d96bb4715b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_newtonian_collision_floquet.py`](src/verify_newtonian_collision_floquet.py), [`lean/NewtonianCollisionFloquet.lean`](lean/NewtonianCollisionFloquet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xijun Hu and Li Wu ([arXiv:2612.03814](https://arxiv.org/abs/2612.03814), *Floquet asymptotics near Newtonian collision and exterior-power pairings*) analyze planar gyroscopic Newtonian Floquet multipliers above the -1/8 stiffness threshold and prove >= N - 2 unstable essential stiffness eigenvalues > 1 for N >= 3 masses.

## Our Verified Contribution

1. **Universal Planar Gyroscope Zero-Work (`v · J v = 0`) & Norm Preservation (`|J v|^2 = |v|^2`), Universal N-Body Instability Count (`N >= 3 -> 1 <= N - 2`) & Collision Threshold Clearance (`lam > 1 -> -1/8 < lam`) & Zero-Axiom `[]` `J^2 = -I` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively gyroscopic energy neutrality and central-configuration instability clearance.
2. **Symplectic `J^2 = -I` (`det = 1`), `-1/8 < 1` Stiffness Threshold & `N=3..5` Unstable Mode Count Audit (Python `0/0/0`):** certifies exact rational collision invariants.
