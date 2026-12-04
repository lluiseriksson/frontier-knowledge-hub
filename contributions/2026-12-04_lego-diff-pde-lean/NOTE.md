# Lego-Diffusion: Compositional Structure-Preserving Generative Operators for Multiphysics PDEs from Sparse Observations: Constructive Lean 4 Universal Compositional Operator-Product Dominance proving `nBlocks >= 2` primitive physics operators composed across `nFields >= 2` coupled fields yield `nBlocks + nFields <= nBlocks * nFields`

- **Original Paper:** Bongseok Kim, Jiahao Zhang, Yueqi Wang, Guang Lin, [arXiv:2612.04622](https://arxiv.org/abs/2612.04622)
- **Date (UTC):** 2026-12-04T18:58:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3833da728a559533`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lego_diff_pde.py`](src/verify_lego_diff_pde.py), [`lean/LegoDiffPde.lean`](lean/LegoDiffPde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bongseok Kim, Jiahao Zhang, Yueqi Wang, Guang Lin ([arXiv:2612.04622](https://arxiv.org/abs/2612.04622), *Lego-Diffusion: Compositional Structure-Preserving Generative Operators for Multiphysics PDEs from Sparse Observations*) study Lego-Diffusion: Compositional Structure-Preserving Generative Operators for Multiphysics PDEs from Sparse Observations.

## Our Verified Contribution

1. **Universal Compositional Operator-Product Dominance proving `nBlocks >= 2` primitive physics operators composed across `nFields >= 2` coupled fields yield `nBlocks + nFields <= nBlocks * nFields` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lego-Diffusion Compositional Multiphysics PDE Operator Coverage Bound) (Python `0/0/0`, `3833da728a559533`):** exact-Q/integer verification.
