# Sweep #26727 — Online Inventory Optimization via Data-driven Offline Simulation (`arXiv:2612.09479`, Cycle #2936)

- **Date:** 2026-12-10
- **Paper:** *Online Inventory Optimization via Data-driven Offline Simulation*, `arXiv:2612.09479` (`Operations Research & Online Learning (cs.LG)`)
- **Contribution:** [#24081 — `contributions/2026-12-10_online_inventory_simulation/NOTE.md`](../contributions/2026-12-10_online_inventory_simulation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26632` | **Verifier SHA-256:** `4afaf5b94047072062ed57eed8857c16065405b7083c6bd6b35e4b8e27b2edde`
- **Verification:** **CLEAN PASS** — `python -W error verify_online_inventory.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OnlineInventorySimulation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stochastic control suites covering multi-period L=1 pipeline balances, importance-sampling unbiasedness, and arrival-prefix monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including net_inventory_pos_neg_split, pipeline_conservation_step, and likelihood_sandwich_ordered (ALL_ZERO_BAD)
