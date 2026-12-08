# MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training (`arXiv:2612.11421`)

- **Cycle:** `#2145` | **Contrib:** `#18811` | **Sweep:** `#20597`
- **Opportunity ID:** `OPP-2026-12-08-20627`
- **Domain:** `LLM Training Graph Scheduling & Collective Rendezvous (cs.AI, cs.DC, cs.PF)`
- **Python Verifier (`-W error`):** [`verify_mgraph_collective_critical_path.py`](./verify_mgraph_collective_critical_path.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ddcfeb00d37d4f8fc00146bd0ad348c24297a790cfa8d626e1b0d315a92ea734`
- **Lean 4.36.0 Module:** [`lean/MgraphCollectiveCriticalPath.lean`](./lean/MgraphCollectiveCriticalPath.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DAG node gap conservation g_v = s_v - r_v >= 0, critical chain telescoping sum (d_v + g_v) = T_end, and collective barrier wait w_p = rho_K - s_p.

- Verified 3 exact-Q multi-rank DAG schedules with collective rendezvous barrier synchronization and critical path telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including chain2_telescope, rendMax2_wait_nonneg, and nodeEnd_eq_s_add_d (ALL_ZERO_BAD)
