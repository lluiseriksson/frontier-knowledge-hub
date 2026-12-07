# Cycle #1399 — Kinematically Constrained Marching for Optimal Reeds–Shepp Nonholonomic Path Planning on 2-D Cartesian Grids

- **Source:** [arXiv:2612.07939](https://arxiv.org/abs/2612.07939) (`cs.RO` / `cs.CG`)
- **Authors:** Ibrahim Ibrahim, Wilm Decré, Jan Swevers
- **Scope:** Exact rational (`fractions.Fraction`) and integer verification of the analytical Reeds–Shepp pivot turning kinematics (`subsec:RS_distance`, equations (295)–(337)): exact turning-center displacement $c_R = (x + r\sin\theta, y - r\cos\theta)$ via unit-circle rational Pythagorean parameterization $((1-t^2)/(1+t^2), 2t/(1+t^2))$, exact right-triangle tangency identity $\|p_{t_1} - p_{t_2}\|_2^2 = \|c_{1R} - c_{2R}\|_2^2$ and $D_2(\theta_2)^2 + r^2 = \|p_3 - c_{2R}(\theta_2)\|_2^2 = H_2(\theta_2)^2$, exact pivot arc-angle conservation $\alpha_1 + \alpha_2 + \theta_2 = \theta_1$, and symmetric classification of the 8 Reeds–Shepp pivot maneuver families ($L^\pm L^\pm, L^\pm R^\pm, R^\pm L^\pm, R^\pm R^\pm$) + discrete 46-class time-flip/reflect closure, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_reeds_shepp_constrained_marching_grid.py`](verify_reeds_shepp_constrained_marching_grid.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ReedsSheppConstrainedMarchingGrid.lean`](lean/ReedsSheppConstrainedMarchingGrid.lean)
