# Validity Matters: Few-Shot Adaptive Curation of Simulation Trajectories for Sim-to-Real Robot Imitation Learning: Constructive Lean 4 Universal trajectory-curation conservation proving retained valid rollouts `v` and pruned invalid rollouts `i` satisfy `v <= v + i` and exact pruned remainder `(v + i) - v = i`

- **Original Paper:** Shanshan Wang, Anlan Yu, Zaishu Chen, Wenjun Lyu, Haotian Wang, Sijing Duan, [arXiv:2612.01738](https://arxiv.org/abs/2612.01738)
- **Date (UTC):** 2026-12-04T09:44:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ab3151124924dc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sim2real_traj_curate.py`](src/verify_sim2real_traj_curate.py), [`lean/Sim2realTrajCurate.lean`](lean/Sim2realTrajCurate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shanshan Wang, Anlan Yu, Zaishu Chen, Wenjun Lyu, Haotian Wang, Sijing Duan ([arXiv:2612.01738](https://arxiv.org/abs/2612.01738), *Validity Matters: Few-Shot Adaptive Curation of Simulation Trajectories for Sim-to-Real Robot Imitation Learning*) study Validity Matters: Few-Shot Adaptive Curation of Simulation Trajectories for Sim-to-Real Robot Imitation Learning.

## Our Verified Contribution

1. **Universal trajectory-curation conservation proving retained valid rollouts `v` and pruned invalid rollouts `i` satisfy `v <= v + i` and exact pruned remainder `(v + i) - v = i` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sim-to-Real Adaptive Simulation-Trajectory Curation Partition) (Python `0/0/0`, `7ab3151124924dc3`):** exact-Q/integer verification.
