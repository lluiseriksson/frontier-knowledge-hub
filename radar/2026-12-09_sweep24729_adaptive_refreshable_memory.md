# Sweep #24729 — Training at Long Context via an Adaptive-Size Refreshable Memory (`arXiv:2612.10052`, Cycle #2718)

- **Date:** 2026-12-09
- **Paper:** *Training at Long Context via an Adaptive-Size Refreshable Memory*, `arXiv:2612.10052` (`Artificial Intelligence, Long-Context Adaptive Refreshable Memory (cs.AI)`)
- **Contribution:** [#22323 — `contributions/2026-12-09_adaptive_refreshable_memory/NOTE.md`](../contributions/2026-12-09_adaptive_refreshable_memory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24634` | **Verifier SHA-256:** `ac354498ce3a5680ccb7193035650b5baae903316fb85111074fd9e33f8942ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_adaptive_refreshable_memory.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdaptiveRefreshableMemory.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 6 memory recurrence trajectories, monotone gating transitions [1,1,0,0,0], and chi2 divergence margin 1/24
- Formalized 20 Init-only Lean 4.36.0 theorems including memStepUpper_bound, retention_eviction_irreversible, and min2_step_increase (ALL_ZERO_BAD)
