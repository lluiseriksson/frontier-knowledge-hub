# Cycle #2173 — Sentinel-1/2 Gated Residual Fusion & Loss Bounds (`arXiv:2612.11360`)

- **Paper:** Mohamed Alimoussa, *What Sentinel-1 Adds to Dense Sentinel-2 Time Series for Canopy Height Mapping*, [`arXiv:2612.11360`](https://arxiv.org/abs/2612.11360) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_sentinel_canopy_gated_fusion.py`](./verify_sentinel_canopy_gated_fusion.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SentinelCanopyGatedFusion.lean`](./lean/SentinelCanopyGatedFusion.lean)

## Verified Core Results
1. **Gated Residual Sentinel-1 Modulation (`eq:z`):** Exact rational checks on $z = z_{\mathrm{S2}} + \alpha \, g \odot (W_v z_{\mathrm{S1}})$ fallback to clean optical representation $z_{\mathrm{S2}}$ when gate $g = 0$ or modulation scale $\alpha = 0$.
2. **Weighted Auxiliary Objective (`eq:L`):** Exact verification of $\mathcal{L} = \mathcal{L}_{\mathrm{main}} + \frac{1}{2}\mathcal{L}_{\mathrm{aux}}$ nonnegativity and monotonicity, plus simplex attention weights summation $\sum_p a_{p,h} = 1$.
