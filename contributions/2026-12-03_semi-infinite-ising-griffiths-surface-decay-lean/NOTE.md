# Semi-Infinite Ising Model Surface Phase Transition: Constructive Lean 4 Universal Ferromagnetic GKS-I Monotonicity, 1D Transfer Factorization & Zero-Axiom [] Plaquette Bulk-Enhancement Kernel

- **Original Paper:** Hao Ge, Xinyi Li, Wenjiu Mei, Aoteng Xia, [arXiv:2612.03704](https://arxiv.org/abs/2612.03704)
- **Date (UTC):** 2026-12-03T09:22:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d84de668cad253d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_semi_infinite_ising_griffiths.py`](src/verify_semi_infinite_ising_griffiths.py), [`lean/SemiInfiniteIsingGriffiths.lean`](lean/SemiInfiniteIsingGriffiths.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Ge, Xinyi Li, Wenjiu Mei, and Aoteng Xia ([arXiv:2612.03704](https://arxiv.org/abs/2612.03704), *The Semi-Infinite Ising Model Revisited: Sharpness of the Surface Phase Transition and Exponential Decay of Truncated Correlations off Criticality*) prove sharpness of the surface transition and exponential decay of truncated correlations in the semi-infinite Ising model.

## Our Verified Contribution

1. **Universal Ferromagnetic GKS-I Positivity & Strict Coupling Monotonicity, Universal 1D Transfer-Matrix Factorization & Zero-Axiom `[]` 4-Spin Plaquette Bulk-Enhancement Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `0 < (r1-1)/(r1+1) < (r2-1)/(r2+1) < 1` for `1 < r1 < r2`, proves the exact 3-spin Markov factorization `(r^2+1) +- 2r = (r +- 1)^2`, and exhaustively certifies over all `16` spin configurations that bulk plaquette coupling strictly boosts surface correlation above the 1D chain with zero axioms.
2. **Exact 6-Spin Boundary-Bulk Strip GKS-I/GKS-II, `J/K` Monotonicity & 1D `tanh(J)^k` Decay Audit (Python `0/0/0`):** verifies exact rational Boltzmann GKS inequalities and surface enhancement over isolated 1D chains.
