# Pruned Report-and-Run: An Optimal APSP Algorithm under the Path-Comparison Model (`arXiv:2612.10885`)

- **Cycle:** `#1949` | **Contrib:** `#18460` | **Sweep:** `#19956`
- **Opportunity ID:** `OPP-2026-12-08-19986`
- **Domain:** `Graph Algorithms & Path-Comparison APSP (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_pruned_report_run_apsp.py`](./verify_pruned_report_run_apsp.py) — `CHECKS=241`, `OVERALL: ALL PASS`, `CERT_SHA256=ff017cc439c222c835511302aec7f509d1f606086aa08257ce0a6c2c11b6134b`
- **Lean 4.36.0 Module:** [`lean/PrunedReportRunApsp.lean`](./lean/PrunedReportRunApsp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Achieves optimal O(n(n+m)) time and O(n^2+m) space APSP / negative-cycle detection under path comparisons via prefix-invariant heap reporting.

- Verified 241 exact-Z Floyd-Warshall negative-edge triangle inequalities, shortest-path prefix invariances D[v,t]=delta(v,t), and heap round sorting
- Formalized 20 Init-only Lean 4.36.0 theorems proving rrSpace_le_rrWork, shortest_path_prefix_additive, and bellman_potential_reweight (ALL_ZERO_BAD)
