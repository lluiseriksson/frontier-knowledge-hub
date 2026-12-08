# Cycle #2138 — Curve-Phase Driving Reference Normalization & Lateral Dynamics (`arXiv:2612.11451`)

- **Paper:** Jaeyoon Kim, Zehui Lu, Yuxuan Fang, Shaoshuai Mou, Junmin Wang, *Online Learning of Driver-Preferred Lateral References for Personalized Automated Driving*, [`arXiv:2612.11451`](https://arxiv.org/abs/2612.11451) (`cs.RO`, `eess.SY`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_curve_phase_driving_reference.py`](./verify_curve_phase_driving_reference.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CurvePhaseDrivingReference.lean`](./lean/CurvePhaseDrivingReference.lean)

## Verified Core Results
1. **Normalized Curve Phase Containment (`eq:normalized_curve_phase`, `eq:curve_angle`):** Exact rational checks on $\theta_c(s) = |\kappa_c|(s - s_c^{\mathrm{in}})$ and $\tau_c(s) = \theta_c(s)/\pi \in [0, 1]$ across arc-length segments $s \in [s_c^{\mathrm{in}}, s_c^{\mathrm{out}}]$ of total sweep $|\kappa_c|(s_c^{\mathrm{out}} - s_c^{\mathrm{in}}) = \pi$.
2. **Discrete Lateral Linear State Update (`eq:discrete_dynamics`):** Exact rational check on linear state transition $\mathbf{x}_{k+1} = A_d \mathbf{x}_k + B_d u_k + E_d \kappa_k$ and equilibrium tracking stability.
