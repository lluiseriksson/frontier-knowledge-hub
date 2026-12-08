# Cycle #2193 — Infrared Small Target Detection IoU <= F1 Dominance & Metrics (`arXiv:2612.11300`)

- **Paper:** Yiming Zhu et al., *Saliency-Conditioned Nonlinear Representation Learning for Infrared Small Target Detection*, [`arXiv:2612.11300`](https://arxiv.org/abs/2612.11300) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_infrared_target_iou_f1_bounds.py`](./verify_infrared_target_iou_f1_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/InfraredTargetIouF1Bounds.lean`](./lean/InfraredTargetIouF1Bounds.lean)

## Verified Core Results
1. **Exact IoU-F1 Dominance Law (`eq:iou`, `eq:f1`):** Exact rational checks confirming $\mathrm{IoU} = \frac{\mathrm{TP}}{G + P - \mathrm{TP}} \le \frac{2\,\mathrm{TP}}{G + P} = F_1 \le 1$ across all confusion counts $0 \le \mathrm{TP} \le \min(G, P)$ with exact harmonic identity $\mathrm{IoU} = \frac{F_1}{2 - F_1}$.
2. **Detection vs. False Alarm Positivity (`eq:pd`, `eq:fa`):** Exact checks on $P_d = N_{\mathrm{det}}/N_{\mathrm{gt}} \in [0, 1]$ and $F_a = N_{\mathrm{false}}/N_{\mathrm{pixels}} \in [0, 1]$.
