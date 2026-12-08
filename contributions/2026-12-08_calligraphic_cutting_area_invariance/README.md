# Cycle #2140 — Calligraphic Cutting Strip Area Invariance & Pixel Blending (`arXiv:2612.11431`)

- **Paper:** Youyou Wang, Ergun Akleman, *Calligraphic Cutting: Discrete Image Resizing with Cuts in Continuous Domain*, [`arXiv:2612.11431`](https://arxiv.org/abs/2612.11431) (`cs.GR`, `cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_calligraphic_cutting_area_invariance.py`](./verify_calligraphic_cutting_area_invariance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CalligraphicCuttingAreaInvariance.lean`](./lean/CalligraphicCuttingAreaInvariance.lean)

## Verified Core Results
1. **Continuous Strip Area & Rejoin Bijection (`thm:cc_area`, `eq:cc_rejoin`):** Exact rational checks on cut area $|CC(f, \lambda)| = \lambda Y_M$, thickness relation $h = \lambda \Delta y / L \le \lambda$, and continuity-preserving rejoin map $T_{f, \lambda}$ clamping gap $\lambda$.
2. **Quadratic Spline Antiderivative & Two-Pixel Blend (`eq:area_color`, `3_implementation.tex`):** Exact check on $C^1$ continuity of $B(z)$ at $z \in \{0, 1\}$ and convex pixel interpolation $I'_{n,i} = w I_{n,i} + (1 - w) I_{n+1,i}$.
