# Sweep #24251 — Extreme-Value Calibrated Q-Learning for Diffusion-Based Offline Reinforcement Learning (`arXiv:2612.10124`, Cycle #2685)

- **Date:** 2026-12-09
- **Paper:** *Extreme-Value Calibrated Q-Learning for Diffusion-Based Offline Reinforcement Learning*, `arXiv:2612.10124` (`Machine Learning & Reinforcement Learning, Diffusion Offline RL (cs.LG)`)
- **Contribution:** [#21920 — `contributions/2026-12-09_soft_bellman_ev_q_learning/NOTE.md`](../contributions/2026-12-09_soft_bellman_ev_q_learning/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24156` | **Verifier SHA-256:** `389a94c6e25d96d95b90608cbed21ec6b54346ff1a1fcafdf0337f6973cdad30`
- **Verification:** **CLEAN PASS** — `python -W error verify_soft_bellman_ev_q_learning.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SoftBellmanEvQLearning.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bellman contraction checks (gamma = 9/10, 3/4, 1/2) and exact probability-simplex Boltzmann weight normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including bellman_gap_factorization, max2_symm, and vp_schedule_variance_conservation (ALL_ZERO_BAD)
