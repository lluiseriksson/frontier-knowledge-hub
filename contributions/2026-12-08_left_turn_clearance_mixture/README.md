# Cycle #2040 — Left-Turn Clearance Time & Convex Mixture Encapsulation (`arXiv:2612.11530`)

- **Paper:** Yu Chul Lee, Junmin Wang, *Interpretable Prediction of Human Drivers' Crossing Order and Pre-Entry Speed Reduction in Unprotected Left-Turn Interactions*, [`arXiv:2612.11530`](https://arxiv.org/abs/2612.11530) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_left_turn_clearance_mixture.py`](./verify_left_turn_clearance_mixture.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LeftTurnClearanceMixture.lean`](./lean/LeftTurnClearanceMixture.lean)

## Verified Core Results
1. **Convex Two-Mode Speed-Reduction Mixture (`eq:mixture`, `eq:ebm-prediction`):** Exact rational verification of $\widehat{D}(\tau) = \widehat{p}_{\mathrm{onc}}(\tau)\widehat{m}_{\mathrm{onc}}(\tau) + [1 - \widehat{p}_{\mathrm{onc}}(\tau)]\widehat{m}_{\mathrm{ego}}(\tau) \in [\min(\widehat{m}_{\mathrm{onc}}, \widehat{m}_{\mathrm{ego}}), \max(\widehat{m}_{\mathrm{onc}}, \widehat{m}_{\mathrm{ego}})]$, plus additive EBM decomposition linearity in driver intercept shift $\delta_{\mathrm{driver}}(d)$.
2. **Pre-Entry Deceleration Ratio & Clearance Margin (`eq:slowing-target`, `eq:clearance-time`):** Exact checks of $\max(v_{\mathrm{ref}} - v_{\mathrm{ego}}, 0) / \max(v_{\mathrm{ref}}, v_{\min}) \in [0, 1]$ for $v_{\mathrm{ego}}, v_{\min} > 0$, and sign partitioning of $\tau_{\mathrm{clr}} = \hat t_{\mathrm{onc,exit}} - \hat t_{\mathrm{ego,entry}}$.
