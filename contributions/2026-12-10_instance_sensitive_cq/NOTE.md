# Instance-Sensitive Query Evaluation Algorithms (`arXiv:2612.09217`)

- **Cycle:** `#3042` | **Contrib:** `#24557` | **Sweep:** `#27278`
- **Opportunity ID:** `OPP-2026-12-10-27183`
- **Domain:** `Databases & Algorithms (cs.DB; cs.DS)`
- **Python Verifier (`-W error`):** [`verify_instance_sensitive_cq.py`](./verify_instance_sensitive_cq.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=53b4faaaf1ae0c613d2c9534ff6d10d2e34314f4fc5d294e094c1b8d79cfad74`
- **Lean 4.36.0 Module:** [`InstanceSensitiveCQ.lean`](./InstanceSensitiveCQ.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hexagon CQ submodular width max{3/2 + rho/6, 5/4 + rho/2, 1 + 2*rho/3} eqn:hexagon:issubw, fat-triangle branch crossover at rho = 3/2 eqn:fat-triangle:issubw, and acyclic hypertree bound 1 + ((k-1)/k)*rho eqn:acyclic:issubw.

- Verified 3 exact-Q information-theoretic query-width suites covering hexagon/fat-triangle submodular envelopes and acyclic hypertree bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fat_triangle_crossover_low, hexagon_branch2_vs_3_high, and acyclic_hypertree_bound_cleared (ALL_ZERO_BAD)
