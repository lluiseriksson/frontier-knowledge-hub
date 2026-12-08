# Cycle #2089 — Reciprocal Resonator Loaded Quality Factor & Coupling Coefficient `beta` (`arXiv:2612.11663`)

- **Paper:** Warren Kincaid, Alec Beaton, Eldon Hard, John M. Franck, *A Reciprocal Approach to Coupling Design: Tuning the Brightness of Modes and the Influence of Silent Modes*, [`arXiv:2612.11663`](https://arxiv.org/abs/2612.11663) (`physics.chem-ph`, `physics.ins-det`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_reciprocal_resonator_q_coupling.py`](./verify_reciprocal_resonator_q_coupling.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ReciprocalResonatorQCoupling.lean`](./lean/ReciprocalResonatorQCoupling.lean)

## Verified Core Results
1. **Loaded vs Unloaded/Radiation Q-Factor Law (`eq:Qbreakdown`, `eq:BetaCoupling`):** Exact rational verification that `1/Q_c = 1/Q_u + 1/Q_r` implies `Q_c = Q_u Q_r / (Q_u + Q_r) < min(Q_u, Q_r)` and coupling parameter `beta = Q_u / Q_r == Q_u / Q_c - 1`, with critical coupling `beta = 1 <-> Q_u = Q_r <-> Q_c = Q_u / 2`.
