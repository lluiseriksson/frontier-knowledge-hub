# Cycle #2178 — Ecosystem Rubisco Assimilation & Stomatal Scaling Bounds (`arXiv:2612.11342`)

- **Paper:** Jisu Han, Weiwei Zhan, Pierre Gentine, *Global variation in ecosystem-scale stomatal and non-stomatal responses to soil drying*, [`arXiv:2612.11342`](https://arxiv.org/abs/2612.11342) (`physics.geo-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_ecophysiology_rubisco_stomatal_bounds.py`](./verify_ecophysiology_rubisco_stomatal_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/EcophysiologyRubiscoStomatalBounds.lean`](./lean/EcophysiologyRubiscoStomatalBounds.lean)

## Verified Core Results
1. **Farquhar Rubisco-Limited Assimilation (`eq:rubisco_limited`):** Exact rational checks on $A_n = V_{c,\max}\frac{C_i - \Gamma^*}{C_i + K_c} - R_d$ bounded strictly below capacity $V_{c,\max} - R_d$ for finite $C_i > \Gamma^*$ and vanishing gross rate at compensation point $C_i = \Gamma^*$.
2. **Ecosystem-to-Leaf Canopy Scaling & Medlyn Stomatal Lower Bound (`eq:eco-to-leaf`, `eq:medlyn`):** Exact checks on $V_{c,\max,\mathrm{eco}} = \mathrm{LAI} \cdot V_{c,\max,\mathrm{leaf}}$ linearity and $g_s \ge g_0$ under positive net assimilation $A_n \ge 0$.
