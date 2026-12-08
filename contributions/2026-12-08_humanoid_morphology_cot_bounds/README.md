# Cycle #2172 — Humanoid Mechanical Cost of Transport & Sole Clearance Bounds (`arXiv:2612.11355`)

- **Paper:** Duarte Santos, Rita Cunha, Pedro U. Lima, *Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal*, [`arXiv:2612.11355`](https://arxiv.org/abs/2612.11355) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_humanoid_morphology_cot_bounds.py`](./verify_humanoid_morphology_cot_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HumanoidMorphologyCotBounds.lean`](./lean/HumanoidMorphologyCotBounds.lean)

## Verified Core Results
1. **Clipped Mechanical Cost of Transport (`CoT`):** Exact rational checks on rectified actuator power sum $\sum_j \max(\tau_j \dot q_j, 0) \ge 0$ and clipped denominator boundedness $\mathrm{CoT} \in [0, c_{\max}]$.
2. **Stance-Leg Separation Constraint (`q_t^*`):** Exact checks on $n(q_t)^\top (f_l(q_t) - f_r(q_t)) \ge d_{\min}$ and smooth mesh tracking energy positivity $E_{\text{mesh}} + \|q_t - q_{t-1}\|_Q^2 + E_{\text{sole}} \ge 0$.
