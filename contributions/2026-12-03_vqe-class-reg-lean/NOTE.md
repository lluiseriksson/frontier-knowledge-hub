# Classical Regularization in Variational Quantum Eigensolvers: from Noiseless Landscapes to Realistic Noise: Constructive Lean 4 Universal L2 Ridge Regularization Hessian Condition-Number Strict-Improvement Theorem

- **Original Paper:** Yury Chernyak, Ijaz Ahamed Mohammad, Martin Plesch, [arXiv:2612.01779](https://arxiv.org/abs/2612.01779)
- **Date (UTC):** 2026-12-03T21:00:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e686fda11be1e82d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vqe_class_reg.py`](src/verify_vqe_class_reg.py), [`lean/VqeClassReg.lean`](lean/VqeClassReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yury Chernyak, Ijaz Ahamed Mohammad, Martin Plesch ([arXiv:2612.01779](https://arxiv.org/abs/2612.01779), *Classical Regularization in Variational Quantum Eigensolvers: from Noiseless Landscapes to Realistic Noise*) demonstrate classical regularization stabilizes variational quantum eigensolver optimization across ill-conditioned and noisy landscapes.

## Our Verified Contribution

1. **Universal L2 Ridge Regularization Hessian Condition-Number Strict-Improvement Theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Ill-Conditioned VQE Hessian Ridge Conditioning Audit (Python `0/0/0`, `e686fda11be1e82d`):** exact-Q/integer verification.
