# Cycle #2058 — Pharmacovigilance Clamped Linear Decay Weight Envelope (`arXiv:2612.11576`)

- **Paper:** Mehdi Sadeqi, *Emergent-Signal Detection and Novel-Candidate Generation for Pharmacovigilance*, [`arXiv:2612.11576`](https://arxiv.org/abs/2612.11576) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pharmacovigilance_linear_weight_schedule.py`](./verify_pharmacovigilance_linear_weight_schedule.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PharmacovigilanceLinearWeightSchedule.lean`](./lean/PharmacovigilanceLinearWeightSchedule.lean)

## Verified Core Results
1. **Clamped Annealing Schedule (`ml_sd_pv_chil.tex`):** Exact rational verification of $w(e) = \max\!\left(w_{\mathrm{final}}^+, w_{\mathrm{init}}^+ + \frac{w_{\mathrm{final}}^+ - w_{\mathrm{init}}^+}{T - 1}\,e\right)$ across epochs $e \ge 0$ ($T \ge 2$, $w_{\mathrm{init}}^+ \ge w_{\mathrm{final}}^+ > 0$): proves exact endpoint interpolation $w(0) = w_{\mathrm{init}}^+$, $w(T-1) = w_{\mathrm{final}}^+$, monotone non-increase, and clamping $w(e) = w_{\mathrm{final}}^+$ for all $e \ge T - 1$.
2. **Convex Weight Enclosure:** Confirms $0 < w_{\mathrm{final}}^+ \le w(e) \le w_{\mathrm{init}}^+$ across all epochs $e \ge 0$.
