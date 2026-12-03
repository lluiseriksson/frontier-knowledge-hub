# SymDCT Symbolic Crystal Diffusion Tensor: Constructive Lean 4 Universal 3-Site Jump-Kinetics Graph Laplacian Dirichlet Identity & PSD x^T L x = sum w_ij (x_i - x_j)^2 >= 0 & Zero-Axiom [] Kernel

- **Original Paper:** Pavel V. Vladimirov, [arXiv:2612.03347](https://arxiv.org/abs/2612.03347)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ad7377f3abd14fb`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_symdct_crystal_diffusion.py`](src/verify_symdct_crystal_diffusion.py), [`lean/SymdctCrystalDiffusion.lean`](lean/SymdctCrystalDiffusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pavel V. Vladimirov ([arXiv:2612.03347](https://arxiv.org/abs/2612.03347), *SymDCT: Symbolic diffusion-tensor computation from atomic-scale jump kinetics in anisotropic crystals*) automates Ishioka--Koiwa graph-theoretic closed-form diffusion tensors from non-Bravais crystal atomic jump networks.

## Our Verified Contribution

1. **Universal 3-Site Symmetric Crystal Jump-Network Laplacian Dirichlet Identity & PSD (`x^T L x = w12*(x1-x2)^2 + w23*(x2-x3)^2 + w13*(x1-x3)^2 >= 0` for ALL `w_ij >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively master-equation dissipative stability and zero-mode probability conservation.
2. **Exact-Q 3-Site Jump-Rate Laplacian & Row-Sum Conservation Audit (Python `0/0/0`):** certifies exact rational Dirichlet quadratic form.
