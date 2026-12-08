# Sweep #19956 — Pruned Report-and-Run: An Optimal APSP Algorithm under the Path-Comparison Model (`arXiv:2612.10885`, Cycle #1949)

- **Date:** 2026-12-08
- **Paper:** *Pruned Report-and-Run: An Optimal APSP Algorithm under the Path-Comparison Model*, `arXiv:2612.10885` (`Graph Algorithms & Path-Comparison APSP (cs.DS)`)
- **Contribution:** [#18460 — `contributions/2026-12-08_pruned_report_run_apsp/NOTE.md`](../contributions/2026-12-08_pruned_report_run_apsp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19986` | **Verifier SHA-256:** `ff017cc439c222c835511302aec7f509d1f606086aa08257ce0a6c2c11b6134b`
- **Verification:** **CLEAN PASS** — `python -W error verify_pruned_report_run_apsp.py` -> `CHECKS=241`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrunedReportRunApsp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 241 exact-Z Floyd-Warshall negative-edge triangle inequalities, shortest-path prefix invariances D[v,t]=delta(v,t), and heap round sorting
- Formalized 20 Init-only Lean 4.36.0 theorems proving rrSpace_le_rrWork, shortest_path_prefix_additive, and bellman_potential_reweight (ALL_ZERO_BAD)
