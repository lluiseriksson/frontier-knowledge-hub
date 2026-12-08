# Cycle #2054 — GEAR-Nav Origin-Anchored Flow Trajectory & Path-Length Triangle Bound (`arXiv:2612.11564`)

- **Paper:** Yohan Abeysinghe, Gershom Seneviratne, Jianyu An, Dinesh Manocha, *GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation*, [`arXiv:2612.11564`](https://arxiv.org/abs/2612.11564) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gearnav_trajectory_origin_refinement.py`](./verify_gearnav_trajectory_origin_refinement.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GearnavTrajectoryOriginRefinement.lean`](./lean/GearnavTrajectoryOriginRefinement.lean)

## Verified Core Results
1. **Origin-Anchored Flow Trajectory & Waypoint Path Telescope (`arxive.tex`):** Exact rational checks on 2D trajectories $x = (p_0, \dots, p_{H-1}) \in \mathbb{R}^{H \times 2}$ anchored at $p_0 = (0,0)$ and flow interpolation $z_\tau = (1-\tau) z_0 + \tau z_1$, confirming end-to-end telescoping $\sum_{t=0}^{H-2} (p_{t+1} - p_t) = p_{H-1}$ and squared-norm triangle/Cauchy–Schwarz inequalities $\|p_{H-1}\|_2^2 \le (H-1) \sum_{t=0}^{H-2} \|p_{t+1} - p_t\|_2^2$.
2. **Frobenius Flow-Matching Objective Non-Negativity:** Exact verification of $\|v_\theta - (z_1 - z_0)\|_F^2 \ge 0$ vanishing identically at optimal flow velocity.
