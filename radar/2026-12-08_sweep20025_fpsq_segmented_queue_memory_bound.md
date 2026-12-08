# Sweep #20025 — FPSQ: Flexible and Performant Segmented Queues with Lock-Free and Wait-Free Progress and Two-Level Index Access (`arXiv:2612.11697`, Cycle #2018)

- **Date:** 2026-12-08
- **Paper:** *FPSQ: Flexible and Performant Segmented Queues with Lock-Free and Wait-Free Progress and Two-Level Index Access*, `arXiv:2612.11697` (`Concurrent Data Structures & Progress Guarantees (cs.DC)`)
- **Contribution:** [#18529 — `contributions/2026-12-08_fpsq_segmented_queue_memory_bound/NOTE.md`](../contributions/2026-12-08_fpsq_segmented_queue_memory_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20055` | **Verifier SHA-256:** `f101f78c06880f525c66accad84fa1a72c4a79e18aa09d728f40d03106309ec7`
- **Verification:** **CLEAN PASS** — `python -W error verify_fpsq_segmented_queue_memory_bound.py` -> `CHECKS=108`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FpsqSegmentedQueueMemoryBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 108 exact rational slot bounds (4+4/B)N vs SCQD (5N) and LCRQ/LPRQ worst-case R(N-1), plus starvation-free index-block cache invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including fpsq_eq_scqd_at_b4, fpsq_scqd_gap, and fpsq_strict_beats_scqd (ALL_ZERO_BAD)
