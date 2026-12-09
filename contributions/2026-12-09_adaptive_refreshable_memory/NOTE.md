# Training at Long Context via an Adaptive-Size Refreshable Memory (`arXiv:2612.10052`)

- **Cycle:** `#2718` | **Contrib:** `#22323` | **Sweep:** `#24729`
- **Opportunity ID:** `OPP-2026-12-09-24634`
- **Domain:** `Artificial Intelligence, Long-Context Adaptive Refreshable Memory (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_adaptive_refreshable_memory.py`](./verify_adaptive_refreshable_memory.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac354498ce3a5680ccb7193035650b5baae903316fb85111074fd9e33f8942ae`
- **Lean 4.36.0 Module:** [`lean/AdaptiveRefreshableMemory.lean`](./lean/AdaptiveRefreshableMemory.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies memory-size recurrence min(W,q) <= |M_q| <= q, irreversible monotone eviction gating, and nonnegative discrete divergence margin.

- Verified 3 exact-Q suites over 6 memory recurrence trajectories, monotone gating transitions [1,1,0,0,0], and chi2 divergence margin 1/24
- Formalized 20 Init-only Lean 4.36.0 theorems including memStepUpper_bound, retention_eviction_irreversible, and min2_step_increase (ALL_ZERO_BAD)
