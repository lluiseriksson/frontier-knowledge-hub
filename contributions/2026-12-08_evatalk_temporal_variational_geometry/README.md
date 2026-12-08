# Cycle #2034 — EVATalk Temporal Finite-Difference Nullspace & Empirical VAE Loss (`arXiv:2612.11716`)

- **Paper:** Ananta R. Bhattarai, Helge Rhodin, Vladislav Golyanik, Kaede Shiohara, *EVATalk: Accurate and Diverse Speech-driven 3D Facial Animation Synthesis with Empirical Variational Autoencoders*, [`arXiv:2612.11716`](https://arxiv.org/abs/2612.11716) (`cs.CV`, `cs.AI`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_evatalk_temporal_variational_geometry.py`](./verify_evatalk_temporal_variational_geometry.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/EvatalkTemporalVariationalGeometry.lean`](./lean/EvatalkTemporalVariationalGeometry.lean)

## Verified Core Results
1. **Second-Order Temporal Acceleration Vanishing (`X_suppl.tex`):** Exact rational/integer checks that the finite-difference acceleration operator $\Delta^2 r_k = r_{k+1} - 2r_k + r_{k-1}$ satisfies $\Delta^2 r_k = 0$ identically on all affine facial motion trajectories $r_k = r_0 + k \cdot v$, while velocity $\Delta r_k = r_k - r_{k-1}$ vanishes on static poses.
2. **Upper-Face Relative Error Bound & ELBO Convexity (`3_method.tex`):** Exact rational verification of normalized upper-face $L_1$ ratios $\frac{\sum |\hat s_v - s_v|}{\sum |s_v|}$, discrete log-sum / KL non-negativity via linearized tangent $q/p - 1 \ge \ln(q/p)$ at $q=p$, and $\lambda_{\mathrm{KL}}$-monotone empirical VAE loss $\mathcal{L} = \lambda_{\mathrm{KL}}\mathcal{L}_{\mathrm{KL}} + \mathcal{L}_{\mathrm{rec}} + \mathcal{L}_{\mathrm{geom}}$.
