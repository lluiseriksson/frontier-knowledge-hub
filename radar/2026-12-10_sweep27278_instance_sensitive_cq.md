# Sweep #27278 — Instance-Sensitive Query Evaluation Algorithms (`arXiv:2612.09217`, Cycle #3042)

- **Date:** 2026-12-10
- **Paper:** *Instance-Sensitive Query Evaluation Algorithms*, `arXiv:2612.09217` (`Databases & Algorithms (cs.DB; cs.DS)`)
- **Contribution:** [#24557 — `contributions/2026-12-10_instance_sensitive_cq/NOTE.md`](../contributions/2026-12-10_instance_sensitive_cq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27183` | **Verifier SHA-256:** `53b4faaaf1ae0c613d2c9534ff6d10d2e34314f4fc5d294e094c1b8d79cfad74`
- **Verification:** **CLEAN PASS** — `python -W error verify_instance_sensitive_cq.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InstanceSensitiveCQ.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q information-theoretic query-width suites covering hexagon/fat-triangle submodular envelopes and acyclic hypertree bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fat_triangle_crossover_low, hexagon_branch2_vs_3_high, and acyclic_hypertree_bound_cleared (ALL_ZERO_BAD)
