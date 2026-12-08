# Cycle #2164 — PhysConSR 2D Gaussian Forward Operator & K-Space Mask (`arXiv:2612.11417`)

- **Paper:** Zhifeng Wang, Long Peng, Xingyue Zhao, Chenyang Zhu, Kai Xu, Renjiao Yi, *PhysConSR: Learning Fast Differentiable Physically-Informed Continuous Medical Super-Resolution via 2D Gaussians*, [`arXiv:2612.11417`](https://arxiv.org/abs/2612.11417) (`cs.CV`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_physconsr_gaussian_fourier_kernel.py`](./verify_physconsr_gaussian_fourier_kernel.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PhysconsrGaussianFourierKernel.lean`](./lean/PhysconsrGaussianFourierKernel.lean)

## Verified Core Results
1. **K-Space Undersampling Forward Operator (`y(k) = P(k) F{x}(k) + eps(k)`):** Exact checks on binary k-space mask idempotence $P(k)^2 = P(k)$, linearity of Fourier superposition $\mathcal{F}\{\sum_i x_i\} = \sum_i \mathcal{F}\{x_i\}$, and residual vanishing at noiseless observed modes.
2. **2D Gaussian Anisotropic Quadratic Forms:** Exact rational checks on positive-definite inverse covariance quadratic exponents $k^\top \Sigma_i k \ge 0$ and zero-frequency symmetry.
