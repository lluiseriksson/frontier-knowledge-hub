# Sweep #20597 — MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training (`arXiv:2612.11421`, Cycle #2145)

- **Date:** 2026-12-08
- **Paper:** *MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training*, `arXiv:2612.11421` (`LLM Training Graph Scheduling & Collective Rendezvous (cs.AI, cs.DC, cs.PF)`)
- **Contribution:** [#18811 — `contributions/2026-12-08_mgraph_collective_critical_path/NOTE.md`](../contributions/2026-12-08_mgraph_collective_critical_path/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20627` | **Verifier SHA-256:** `ddcfeb00d37d4f8fc00146bd0ad348c24297a790cfa8d626e1b0d315a92ea734`
- **Verification:** **CLEAN PASS** — `python -W error verify_mgraph_collective_critical_path.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MgraphCollectiveCriticalPath.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-rank DAG schedules with collective rendezvous barrier synchronization and critical path telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including chain2_telescope, rendMax2_wait_nonneg, and nodeEnd_eq_s_add_d (ALL_ZERO_BAD)
