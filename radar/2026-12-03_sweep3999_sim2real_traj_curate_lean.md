# Sweep #3999 — Validity Matters: Few-Shot Adaptive Curation of Simulation Trajectories for Sim-to-Real Robot Imitation Learning: Constructive Lean 4 Universal trajectory-curation conservation proving retained valid rollouts `v` and pruned invalid rollouts `i` satisfy `v <= v + i` and exact pruned remainder `(v + i) - v = i` (`arXiv:2612.01738`)

- **Date (UTC):** 2026-12-04T09:44:52Z
- **Original author(s):** Shanshan Wang, Anlan Yu, Zaishu Chen, Wenjun Lyu, Haotian Wang, Sijing Duan ([arXiv:2612.01738](https://arxiv.org/abs/2612.01738))
- **Contribution:** `contributions/2026-12-04_sim2real-traj-curate-lean` (#3899)
- **Verification:** Python `0/0/0` (`7ab3151124924dc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal trajectory-curation conservation proving retained valid rollouts `v` and pruned invalid rollouts `i` satisfy `v <= v + i` and exact pruned remainder `(v + i) - v = i` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sim-to-Real Adaptive Simulation-Trajectory Curation Partition) (`0/0/0`):** exact arithmetic audit (`7ab3151124924dc3`).
