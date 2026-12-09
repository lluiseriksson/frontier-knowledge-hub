# Extreme-Value Calibrated Q-Learning for Diffusion-Based Offline Reinforcement Learning (`arXiv:2612.10124`)

- **Cycle:** `#2685` | **Contrib:** `#21920` | **Sweep:** `#24251`
- **Opportunity ID:** `OPP-2026-12-09-24156`
- **Domain:** `Machine Learning & Reinforcement Learning, Diffusion Offline RL (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_soft_bellman_ev_q_learning.py`](./verify_soft_bellman_ev_q_learning.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=389a94c6e25d96d95b90608cbed21ec6b54346ff1a1fcafdf0337f6973cdad30`
- **Lean 4.36.0 Module:** [`lean/SoftBellmanEvQLearning.lean`](./lean/SoftBellmanEvQLearning.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gamma-contraction of soft Bellman backups ||T Q1 - T Q2|| <= gamma ||Q1 - Q2|| and calibrated prior-tilted Boltzmann weights.

- Verified 3 exact-Q Bellman contraction checks (gamma = 9/10, 3/4, 1/2) and exact probability-simplex Boltzmann weight normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including bellman_gap_factorization, max2_symm, and vp_schedule_variance_conservation (ALL_ZERO_BAD)
