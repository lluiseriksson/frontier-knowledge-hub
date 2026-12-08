# The Dynamic DRF Family: Rollback, Catch-up, and Precomputed Allocation (`arXiv:2612.10904`)

- **Cycle:** `#1955` | **Contrib:** `#18466` | **Sweep:** `#19962`
- **Opportunity ID:** `OPP-2026-12-08-19992`
- **Domain:** `Distributed, Parallel, and Cluster Computing (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_dynamic_drf_rollback_catchup.py`](./verify_dynamic_drf_rollback_catchup.py) — `CHECKS=77`, `OVERALL: ALL PASS`, `CERT_SHA256=979d126cea81aa0babbce556802e3d385eea3709e4c097412da58cf329249d2a`
- **Lean 4.36.0 Module:** [`lean/DynamicDrfRollbackCatchup.lean`](./lean/DynamicDrfRollbackCatchup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Rollback DDRF converges to fresh Static DRF allocation under fixed tie-breaking while minimizing total task stops to the L1- feasibility lower bound.

- Verified 77 exact-Q discrete multi-resource water-filling schedules, bottleneck saturation, and minimal L1- task-stop transitions
- Formalized 20 Init-only Lean 4.36.0 theorems including rollback_minimality_lb, rollback_stop_conservation, and kept_resUsage_feasible (ALL_ZERO_BAD)
