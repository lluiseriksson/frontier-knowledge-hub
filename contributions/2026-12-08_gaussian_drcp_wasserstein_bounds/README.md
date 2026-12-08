# Cycle #2123 — Rate-Distortion-Perception Wasserstein Tradeoff Bounds (`arXiv:2612.11482`)

- **Paper:** Likun Cai, Jun Chen, Ashish Khisti, *Perception-Aware Structured Coding for Gaussian Source with Limited Common Randomness*, [`arXiv:2612.11482`](https://arxiv.org/abs/2612.11482) (`cs.IT`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gaussian_drcp_wasserstein_bounds.py`](./verify_gaussian_drcp_wasserstein_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GaussianDrcpWassersteinBounds.lean`](./lean/GaussianDrcpWassersteinBounds.lean)

## Verified Core Results
1. **Gaussian Rate-Distortion-Perception Relaxation Monotonicity (`thm:fundamental-limits`):** Exact rational checks on $D(R) \le D(R, P) \le D(R, C, P)$ when restricting common randomness $C$ or strengthening perception threshold $P \ge 0$.
2. **Closed-Form Scalar Gaussian W2-Perceived Distortion (`gaussian_rdp_nested_lattice_proof.tex`):** Exact rational check on quadratic Wasserstein-2 mismatch $W_2^2(\mathcal{N}(0, \sigma_X^2), \mathcal{N}(0, \sigma_{\hat X}^2)) = (\sigma_X - \sigma_{\hat X})^2 \ge 0$ and perfect perception $P = 0 \implies D(R, 0) = 2 \sigma^2 (1 - \sqrt{1 - 2^{-2R}})$ cleared-square rational cases cleanly in $\mathbb{Q}$.
