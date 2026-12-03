# Structure-Preserving ALE FEM for Two-Phase Inductionless MHD Flows: Constructive Lean 4 Universal Backward-Euler Unconditional Kinetic-Energy Dissipation, Two-Cell Divergence-Free Flux Cancellation & Zero-Axiom [] Kernel

- **Original Paper:** Shitian Dong, Haiyan Su, Zongze Yang, Quan Zhao, [arXiv:2612.03292](https://arxiv.org/abs/2612.03292)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9468b6761d5345fe`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ale_imhd_structure_fem.py`](src/verify_ale_imhd_structure_fem.py), [`lean/AleImhdStructureFem.lean`](lean/AleImhdStructureFem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shitian Dong, Haiyan Su, Zongze Yang, and Quan Zhao ([arXiv:2612.03292](https://arxiv.org/abs/2612.03292), *A Structure-Preserving ALE Finite Element Method with Exact Volume, Mass, and Charge Conservation for Two-Phase Inductionless MHD Flows*) construct an unconditionally energy-stable, exactly divergence-free Piola-ALE FEM for two-phase IMHD.

## Our Verified Contribution

1. **Universal Backward-Euler Unconditional Energy Dissipation (`(u1 - u0)*u1 = -damp <= 0 -> u1^2 - u0^2 = -(u1 - u0)^2 - 2*damp <= 0`), Universal Two-Cell Divergence-Free Interface-Flux Cancellation & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively unconditional backward-Euler energy stability and exact flux cancellation.
2. **Exact-Q Backward-Euler Decay (`5/2 -> 15/7`) & Div-Free Flux Audit (Python `0/0/0`):** verifies exact rational energy decay.
