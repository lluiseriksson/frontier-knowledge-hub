# Cycle #2080 — R-HDLO Hollow Deformable Object Residual Predictive Dynamics (`arXiv:2612.11634`)

- **Paper:** Uksang Yoo, Shamak Gowda, Nikhil Jain et al., *R-HDLO: Routing Hoses and Tubing Using Learned Predictive Dynamics for Hollow Deformable Linear Objects*, [`arXiv:2612.11634`](https://arxiv.org/abs/2612.11634) (`cs.RO`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_r_hdlo_predictive_dynamics_bounds.py`](./verify_r_hdlo_predictive_dynamics_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/RHdloPredictiveDynamicsBounds.lean`](./lean/RHdloPredictiveDynamicsBounds.lean)

## Verified Core Results
1. **Nominal + Learned Residual State Transition (`eq:dynamics`):** Exact rational checks on `C_{t+1} = C_t + b(C_t, a_t) + r_theta(C_t, a_t)`, verifying zero-residual baseline reduction, step-norm triangle bound `||C_{t+1} - C_t||_2^2 <= 2(||b||^2 + ||r_theta||^2)`, and `T`-step state displacement telescoping.
