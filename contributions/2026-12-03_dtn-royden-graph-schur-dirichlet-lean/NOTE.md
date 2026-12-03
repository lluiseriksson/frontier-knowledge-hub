# Dirichlet-to-Neumann Operators on Royden Boundaries of Infinite Graphs: Constructive Lean 4 Universal Discrete Dirichlet Principle & Schur-Complement Conductance, Steklov Spectrum & Zero-Axiom [] Kernel

- **Original Paper:** Noema Nicolussi, Milos Puda, [arXiv:2612.02731](https://arxiv.org/abs/2612.02731)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`873cfdcc737a4dfd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dtn_royden_graph_schur.py`](src/verify_dtn_royden_graph_schur.py), [`lean/DtNRoydenGraphSchur.lean`](lean/DtNRoydenGraphSchur.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Noema Nicolussi and Milos Puda ([arXiv:2612.02731](https://arxiv.org/abs/2612.02731), *Spectral estimates for Dirichlet-to-Neumann operators on the Royden boundary of infinite graphs*) establish spectral bounds for Dirichlet-to-Neumann (Steklov) operators on discrete graph boundaries.

## Our Verified Contribution

1. **Universal Discrete Dirichlet Principle & Schur-Complement Series-Conductance Identity, Universal 2-Boundary Steklov Spectrum & Zero-Axiom `[]` Series Conductance Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(a+b)(a(u0-x)^2 + b(x-u1)^2) = ab(u0-u1)^2 + ((a+b)x - (a u0 + b u1))^2 >= ab(u0-u1)^2`, establishing harmonic energy minimization and exact Schur conductance `ab/(a+b)`.
2. **5-Vertex Weighted Graph Exact DtN Schur Complement `Lambda`, Pythagorean Harmonic Decomposition & Steklov Eigenvalue Audit (Python `0/0/0`):** certifies `E(u_B, u_I^* + w_I) = u_B^T Lambda u_B + w_I^T L_{II} w_I`.
