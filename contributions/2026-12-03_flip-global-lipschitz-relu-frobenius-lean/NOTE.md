# FLIP Global Lipschitz Estimation for Feedforward Networks: Constructive Lean 4 Universal ReLU 1-Lipschitz Contraction & Monotonicity, Rank-1 Frobenius Saturation & Zero-Axiom [] MLP Product Kernel

- **Original Paper:** Hongbo Chen, Zihao Ren, [arXiv:2612.04353](https://arxiv.org/abs/2612.04353)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0281c1a8fd2a82f7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_flip_global_lipschitz_relu.py`](src/verify_flip_global_lipschitz_relu.py), [`lean/FLIPGlobalLipschitzReLU.lean`](lean/FLIPGlobalLipschitzReLU.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongbo Chen and Zihao Ren ([arXiv:2612.04353](https://arxiv.org/abs/2612.04353), *FLIP: Fast and Accurate Global Lipschitz Estimation for Large Feedforward Networks*) introduce fast global Lipschitz upper bounds for deep feedforward ReLU networks.

## Our Verified Contribution

1. **Universal ReLU 1-Lipschitz Contraction `(ReLU(x) - ReLU(y))^2 <= (x - y)^2` & Monotonicity, Universal 2x2 Rank-1 Frobenius-Lipschitz Saturation `||W v||_2^2 = ||W||_F^2 ||v||_2^2` & Zero-Axiom `[]` MLP Product Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively ReLU nonexpansiveness and exact rank-1 saturation of the Frobenius upper bound.
2. **169-Pair ReLU 1-Lipschitz, 600-Pair 2-Layer ReLU MLP Global Lipschitz Bound & Rank-1 Tightness Audit (Python `0/0/0`):** certifies `||f(x)-f(y)||^2 <= 400 ||x-y||^2` and strict spectral-vs-Frobenius gap `9 < 10`.
