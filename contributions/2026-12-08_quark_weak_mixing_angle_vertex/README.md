# Cycle #2191 — Electroweak Z-Quark Vertex Couplings & Weak Mixing Angle (`arXiv:2612.11294`)

- **Paper:** Tanmoy Pati, Narayan Rana, Alessandro Vicini, *Higher-Order Corrections to the Quark Effective Weak Mixing Angle*, [`arXiv:2612.11294`](https://arxiv.org/abs/2612.11294) (`hep-ph`, `hep-ex`, `hep-th`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_quark_weak_mixing_angle_vertex.py`](./verify_quark_weak_mixing_angle_vertex.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/QuarkWeakMixingAngleVertex.lean`](./lean/QuarkWeakMixingAngleVertex.lean)

## Verified Core Results
1. **Standard-Model Quark Vector/Axial Couplings (`eq:vertex`, `eq:sweff`):** Exact rational checks on up/down-type quarks ($T_3^u = +1/2, e_u = +2/3$; $T_3^d = -1/2, e_d = -1/3$) confirming $g_v^f = T_3^f/2 - e_f s_w^2$, $g_a^f = T_3^f/2$, and exact Born identity $\sin^2 \theta_{\mathrm{eff}}^f = \frac{T_3^f}{2 e_f}(1 - g_v^f / g_a^f) = s_w^2$.
2. **Universal Vector Shift Cancellation:** Exact checks on higher-order form-factor ratio linear response preserving weak-isospin sign invariance.
