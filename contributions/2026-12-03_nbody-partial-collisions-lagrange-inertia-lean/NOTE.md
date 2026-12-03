# Partial Collisions & Morse Index in the Gravitational N-Body Problem: Constructive Lean 4 Universal 3-Body Lagrange Inertia Identity, Equilateral Central-Configuration Force Law & Zero-Axiom [] Virial Kernel

- **Original Paper:** Xijun Hu, Alessandro Portaluri, Li Wu, [arXiv:2612.03843](https://arxiv.org/abs/2612.03843)
- **Date (UTC):** 2026-12-03T10:29:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9824c2e2fecf701c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nbody_partial_collisions_morse.py`](src/verify_nbody_partial_collisions_morse.py), [`lean/NBodyPartialCollisionsMorse.lean`](lean/NBodyPartialCollisionsMorse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xijun Hu, Alessandro Portaluri, and Li Wu ([arXiv:2612.03843](https://arxiv.org/abs/2612.03843), *Partial collisions and Morse index in the gravitational N-body problem*) establish Morse-index and Maslov-index bounds for partial collision trajectories in the gravitational `N`-body problem.

## Our Verified Contribution

1. **Universal 3-Body Center-of-Mass Lagrange Moment-of-Inertia Identity, Universal Equilateral Central-Configuration Radial Force Law & Zero-Axiom `[]` Lagrange-Jacobi Virial Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `M * sum m_i q_i^2 = sum_{i<j} m_i m_j (q_i - q_j)^2` under `sum m_i q_i = 0`, proves exact radial central-configuration force for arbitrary masses `(m1, m2, m3)`, and certifies the virial equilibrium law with zero axioms.
2. **4-Body CM Inertia, Arbitrary-Mass Lagrange Central Configuration & Kepler Virial Audit (Python `0/0/0`):** verifies exact rational center-of-mass inertia identity and circular virial vanishing `4E + 2U = 0`.
