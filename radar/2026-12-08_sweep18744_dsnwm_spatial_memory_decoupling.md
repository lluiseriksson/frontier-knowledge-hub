# Sweep #18744 — Markov Localize-Then-Retrieve Shortcut Decomposition & Unseen-Scene World Model Dominance (`arXiv:2612.09794`, Cycle #1627)

- **Date:** 2026-12-08
- **Paper:** *Decoupling Spatial Memory in Navigation World Models*, `arXiv:2612.09794` (`Navigation World Models, Shortcut Learning & Adversarial Representation Learning (cs.CV, cs.LG)`)
- **Contribution:** [#17477 — `contributions/2026-12-08_dsnwm_spatial_memory_decoupling/NOTE.md`](../contributions/2026-12-08_dsnwm_spatial_memory_decoupling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18774` | **Lemma ID:** `LEM-2026-12-08-333316986`
- **Verification:** **CLEAN PASS** — python -W error verify_dsnwm_spatial_memory_decoupling.py -> CHECKS=38/38, OVERALL: ALL PASS; lean -DwarningAsError=true DsnwmSpatialMemoryDecoupling.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `10b387e4ef06a18f8c53779842cc2b5a44ae04a3c045e0d453c3263ffb04d996`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact stochastic Markov-chain conservation proof verifying the localize-then-retrieve decomposition sum p(o_{t+1}|x_{t+1})*p(x_{t+1}|x_t,a_t)*p(x_t|o_t) = 1
Exact Conditional Flow Matching linear interpolant convexity verification z^tau = (1 - tau)*eps + tau*z_{t+1} preserving target range bounds
Complete 12-column Table 1 unseen-scene audit (DINO, DreamSim, FID, LPIPS at 1s/2s/4s): DS-NWM improves every metric across all horizons (>10% FID reduction at 1s/2s)
