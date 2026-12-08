# Cycle #2104 — Relaxation-Aware McCormick Concave-Convex Gap & Enclosure (`arXiv:2612.11610`)

- **Paper:** Jannik T. Lüthje, Alexander Mitsos, *Relaxation-Aware Artificial Neural Network Training for Deterministic Global Optimization*, [`arXiv:2612.11610`](https://arxiv.org/abs/2612.11610) (`math.OC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_mccormick_relaxation_tightness_gap.py`](./verify_mccormick_relaxation_tightness_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MccormickRelaxationTightnessGap.lean`](./lean/MccormickRelaxationTightnessGap.lean)

## Verified Core Results
1. **Convex/Concave Relaxation Gap (`eq:score`):** Exact rational verification that for bilinear product `x * y` over box `[x_L, x_U] x [y_L, y_U]`, classical McCormick envelopes satisfy exact enclosure `f^{cv}(x, y) <= x * y <= f^{cc}(x, y)` and nonnegative mean relaxation gap `score = (1/N) sum (f^{cc}(x_n) - f^{cv}(x_n)) >= 0`, vanishing identically on box boundaries!
