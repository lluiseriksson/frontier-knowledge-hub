# Multi-Multi-DDM (m^2DDM) Flocking Coherence: Constructive Lean 4 Universal 2D Two-Agent Flocking Polarization Parallelogram Identity 2*(||v1||^2+||v2||^2) - ||v1+v2||^2 = ||v1-v2||^2 >= 0 & Zero-Axiom [] Kernel

- **Original Paper:** Finn Dawson, Oscar de Wit, Joseph Hansell, Alessandro D'Attanasio, Francesca Di Cecio et al., [arXiv:2612.02085](https://arxiv.org/abs/2612.02085)
- **Date (UTC):** 2026-12-03T14:18:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`189bb088b0f84c97`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_m2ddm_flocking_anisotropy.py`](src/verify_m2ddm_flocking_anisotropy.py), [`lean/M2ddmFlockingAnisotropy.lean`](lean/M2ddmFlockingAnisotropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Finn Dawson, Oscar de Wit, Joseph Hansell, Alessandro D'Attanasio, Francesca Di Cecio et al. ([arXiv:2612.02085](https://arxiv.org/abs/2612.02085), *An approach to characterise dynamics and extract space and time coherence without object tracking or identification, the example of flocking: m^2DDM*) extract flock size and directional motion anisotropy directly from video tiles and episodes.

## Our Verified Contribution

1. **Universal 2D Two-Agent Flocking Polarization Parallelogram Identity & Bound (`2*(||v1||^2 + ||v2||^2) - ||v1 + v2||^2 = ||v1 - v2||^2 >= 0`) & Zero-Axiom `[]` Aligned-vs-Orthogonal Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact maximal polarization at aligned velocities.
2. **Exact-Q Aligned (`gap = 0`) vs Orthogonal (`gap = 2`) Polarization Audit (Python `0/0/0`):** verifies exact anisotropy gap.
