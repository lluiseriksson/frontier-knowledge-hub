# Understanding Gradient Dynamics of Restricted Boltzmann Machines for Variational Inference: Constructive Lean 4 Universal RBM Phase-Balance Characterization proving that the contrastive positive-minus-negative phase gradient `(pPos : Int) - pNeg` vanishes identically if and only if data-clamped and model-free moments match `pPos = pNeg`

- **Original Paper:** Yuehaw Khoo, Jingbin Pan, [arXiv:2612.05267](https://arxiv.org/abs/2612.05267)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fff25ad402780958`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rbm_grad_vi.py`](src/verify_rbm_grad_vi.py), [`lean/RbmGradVi.lean`](lean/RbmGradVi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuehaw Khoo, Jingbin Pan ([arXiv:2612.05267](https://arxiv.org/abs/2612.05267), *Understanding Gradient Dynamics of Restricted Boltzmann Machines for Variational Inference*) study Understanding Gradient Dynamics of Restricted Boltzmann Machines for Variational Inference.

## Our Verified Contribution

1. **Universal RBM Phase-Balance Characterization proving that the contrastive positive-minus-negative phase gradient `(pPos : Int) - pNeg` vanishes identically if and only if data-clamped and model-free moments match `pPos = pNeg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Restricted Boltzmann Machine Variational Gradient Stationary-Point Characterization) (Python `0/0/0`, `fff25ad402780958`):** exact-Q/integer verification.
