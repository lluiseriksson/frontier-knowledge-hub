# Cycle #2025 — PALA Temporal Laplacian Smoothing & Rank-Stability Alignment (`arXiv:2612.11706`)

- **Paper:** Zixiang Zhao, Yanfei Gong, Hyojun Go, Ping Liu, Konrad Schindler, *Physics First, Aesthetics Later: Efficient Inference-Time Reward Alignment for Video Generation*, [`arXiv:2612.11706`](https://arxiv.org/abs/2612.11706) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pala_denoising_compute_allocation.py`](./verify_pala_denoising_compute_allocation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PalaDenoisingComputeAllocation.lean`](./lean/PalaDenoisingComputeAllocation.lean)

## Verified Core Results
1. **Temporal Laplacian Tikhonov Optimality (`eq:s_smooth`, `eq:s_smoothing_objective`):** Exact rational verification that solving $(I + \mu L)\widetilde{G} = G$ uniquely maximizes $\langle G, V\rangle_F - \tfrac{1}{2}\|V\|_F^2 - \tfrac{\mu}{2}\|DV\|_F^2$ via first-order normal equations, shrinking high-frequency temporal differences $\|D\widetilde{G}\|_F^2 \le \|DG\|_F^2$.
2. **Cosine Surprise, Kendall Rank Stability & Stage Cost Accounting (`eq:terminal_surprise`, `eq:rank_stability`, `eq:s_cost`):** Exact checks of $S(x) \in [0, 2]$, $\kappa(a,b) = \kappa(b,a) \in [-1, 1]$ with $\kappa(a,a)=1$ on strict rankings, and additive stage-compute allocation $C = \sum_k n_k t_k + C_{\mathrm{guide}}$.
