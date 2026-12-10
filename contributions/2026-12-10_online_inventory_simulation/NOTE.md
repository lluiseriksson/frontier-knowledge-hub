# Online Inventory Optimization via Data-driven Offline Simulation (`arXiv:2612.09479`)

- **Cycle:** `#2936` | **Contrib:** `#24081` | **Sweep:** `#26727`
- **Opportunity ID:** `OPP-2026-12-10-26632`
- **Domain:** `Operations Research & Online Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_online_inventory.py`](./verify_online_inventory.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4afaf5b94047072062ed57eed8857c16065405b7083c6bd6b35e4b8e27b2edde`
- **Lean 4.36.0 Module:** [`OnlineInventorySimulation.lean`](./OnlineInventorySimulation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies (s, S) replenishment renewal transitions eq:order and eq:position with lead time L=1, pipeline net-inventory conservation eq:net, piecewise holding/backorder algebra eq:cost, and Radon-Nikodym density bounds eq:demand-transition.

- Verified 3 exact-Q stochastic control suites covering multi-period L=1 pipeline balances, importance-sampling unbiasedness, and arrival-prefix monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including net_inventory_pos_neg_split, pipeline_conservation_step, and likelihood_sandwich_ordered (ALL_ZERO_BAD)
