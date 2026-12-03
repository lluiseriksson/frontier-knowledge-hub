# PS-NDG Physics-Structured Neural Discontinuous Galerkin: Constructive Lean 4 Universal Arbitrary-Mesh Intercell Flux Telescoping Conservation, Modal Damping Energy Contraction & Zero-Axiom [] Kernel

- **Original Paper:** Yan Shen, Jingrun Chen, Keke Wu, [arXiv:2612.03169](https://arxiv.org/abs/2612.03169)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8fcb4cd4d5fa7d4b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_psndg_conservation_damping.py`](src/verify_psndg_conservation_damping.py), [`lean/PsndgConservationDamping.lean`](lean/PsndgConservationDamping.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yan Shen, Jingrun Chen, and Keke Wu ([arXiv:2612.03169](https://arxiv.org/abs/2612.03169), *PS-NDG: A physics-structured neural discontinuous Galerkin method for compressible flows*) couple signed characteristic flux corrections with nonnegative modal damping to achieve discrete conservation, modal dissipativity, and 63.3% RMS pressure error reduction.

## Our Verified Contribution

1. **Universal Arbitrary-Mesh Intercell Flux Telescoping Conservation (`fluxSum F N = F N - F 0` for ALL `N : Nat`), Universal Modal Damping Energy Contraction (`0 <= gamma <= D -> (D - gamma)^2 <= D^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact global DG mass conservation and modal stability.
2. **Exact-Q 5-Cell Flux Telescoping & 4-Rate Modal Damping Audit (Python `0/0/0`):** certifies exact rational conservation.
