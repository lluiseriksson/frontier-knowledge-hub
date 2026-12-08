# Cycle #1986 — Spectral Hann-Blend Acoustic Transfer in Situated Multi-Party Dialogue (`arXiv:2612.11378`)

- **Paper:** Heeseung Yun, Sehun Lee, Sang Hoon Woo, Yoonji Nam, Sung-Feng Huang, Chao-Han Huck Yang, Gunhee Kim, *SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance*, [`arXiv:2612.11378`](https://arxiv.org/abs/2612.11378) (`cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_sitcom_spectral_hann_blend.py`](./verify_sitcom_spectral_hann_blend.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/SitcomSpectralHannBlend.lean`](./lean/SitcomSpectralHannBlend.lean)

## Verified Core Results
1. **Low/High-Band Raised-Cosine Spectral Blending (`eq:blend`):** For $\hat{H}(f) = W(f)\,g\,H_o(f) + (1 - W(f))\,H_d(f)$ with $W(f) = \cos^2\!\bigl(\frac{\pi}{2}\operatorname{clip}_{[0,1]}((f - f_{\mathrm{low}})/(f_{\mathrm{high}} - f_{\mathrm{low}}))\bigr)$, exact partition-of-unity closure $W(f) + (1 - W(f)) = 1$ holds pointwise, giving pure omni gain $g H_o(f)$ for $f \le f_{\mathrm{low}}$, symmetric midpoint blend $\tfrac{1}{2}(g H_o + H_d)$ at $f = (f_{\mathrm{low}} + f_{\mathrm{high}})/2$, and pure directional HATS response $H_d(f)$ for $f \ge f_{\mathrm{high}}$.
2. **Exact Energy & Convexity Invariants:** $\cos^2\theta + \sin^2\theta = 1$ on rational Pythagorean triples $c^2 + s^2 = h^2$, monotonicity of $\operatorname{clip}_{[0,1]}$, and convex-hull bounds $\min(gH_o, H_d) \le \hat{H}(f) \le \max(gH_o, H_d)$.
