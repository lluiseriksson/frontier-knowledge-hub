# Cycle #2183 — Active Learning Batch Fisher Trace & Variance Gain (`arXiv:2612.11320`)

- **Paper:** Dimitrios Kourtesis et al., *Label-efficient active learning for early transient classification*, [`arXiv:2612.11320`](https://arxiv.org/abs/2612.11320) (`astro-ph.IM`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_transient_active_bald_gain.py`](./verify_transient_active_bald_gain.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TransientActiveBaldGain.lean`](./lean/TransientActiveBaldGain.lean)

## Verified Core Results
1. **Batch Fisher Information Trace (`eq:fisher_batch`):** Exact diagonal positive-definite matrix inversion checks on $\operatorname{tr}(\bar F_{U_t}(I + F_{L_t} + F_S)^{-1}) \ge 0$ proving strict monotonicity reduction as labeled set $F_{L_t}$ or batch $F_S$ grows.
2. **Ensemble Disagreement BALD Jensen Gap:** Exact quadratic impurity proxy $H_{\mathrm{q}}(p) = 1 - \sum_c p_c^2$ verifying Jensen concavity $H_{\mathrm{q}}(\bar p) - \frac{1}{S}\sum_s H_{\mathrm{q}}(p^{(s)}) = \frac{1}{S}\sum_s \|p^{(s)} - \bar p\|_2^2 \ge 0$ strictly in exact rationals!
