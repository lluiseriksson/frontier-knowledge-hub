# Cycle #2045 — Spinning Sidewinding Quadrature Waves & Lissajous Envelope (`arXiv:2612.11540`)

- **Paper:** Hangjun Liu, Xiyuan Wang, Grigoriy Blekherman, Baxi Chong, *Spinning Sidewinding: Gravity-Assisted Rolling for Rapid Snake Robot Locomotion*, [`arXiv:2612.11540`](https://arxiv.org/abs/2612.11540) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_snake_robot_sidewinding_phase.py`](./verify_snake_robot_sidewinding_phase.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SnakeRobotSidewindingPhase.lean`](./lean/SnakeRobotSidewindingPhase.lean)

## Verified Core Results
1. **Quadrature Rolling Gait Elliptic Conservation (`eq:roll`, `eq:sidewind`):** Verifies over rational Pythagorean circle parameters $(c_t, s_t) \in S^1$ ($c_t^2 + s_t^2 = 1$) that yaw–pitch rolling coordinates $\alpha_y = A_y s_t, \alpha_p = A_p c_t$ obey exact elliptical envelope conservation $(\alpha_y/A_y)^2 + (\alpha_p/A_p)^2 = 1$, bounding maximum curvature $A_y^2 s_t^2 + A_p^2 c_t^2 \in [\min(A_y^2, A_p^2), \max(A_y^2, A_p^2)]$.
2. **Discrete Traveling-Wave Orthogonality:** Verifies orthogonality $\sum_{t=0}^{N-1} \sin\!\left(\tfrac{2\pi k t}{N}\right)\cos\!\left(\tfrac{2\pi k t}{N}\right) = 0$ over exact roots-of-unity / regular $4m$-gons and spatial wave winding symmetry.
