# Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning: Constructive Lean 4 Universal goal-metric planning bound proving whenever direct distance `dXZ` obeys the triangle inequality (`dXZ <= dXY + dYZ`), augmenting the waypoint path by any nonnegative cost `c` preserves `dXZ <= dXY + dYZ + c`

- **Original Paper:** Marc Höftmann, Jan Robine, Stefan Harmeling, [arXiv:2612.01869](https://arxiv.org/abs/2612.01869)
- **Date (UTC):** 2026-12-04T09:44:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58b151b23352197e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leworld_goal_metric.py`](src/verify_leworld_goal_metric.py), [`lean/LeworldGoalMetric.lean`](lean/LeworldGoalMetric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marc Höftmann, Jan Robine, Stefan Harmeling ([arXiv:2612.01869](https://arxiv.org/abs/2612.01869), *Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning*) study Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning.

## Our Verified Contribution

1. **Universal goal-metric planning bound proving whenever direct distance `dXZ` obeys the triangle inequality (`dXZ <= dXY + dYZ`), augmenting the waypoint path by any nonnegative cost `c` preserves `dXZ <= dXY + dYZ + c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LeWorldModel Goal-Metric Triangle-Slack Conservation) (Python `0/0/0`, `58b151b23352197e`):** exact-Q/integer verification.
