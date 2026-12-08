# FPSQ: Flexible and Performant Segmented Queues with Lock-Free and Wait-Free Progress and Two-Level Index Access (`arXiv:2612.11697`)

- **Cycle:** `#2018` | **Contrib:** `#18529` | **Sweep:** `#20025`
- **Opportunity ID:** `OPP-2026-12-08-20055`
- **Domain:** `Concurrent Data Structures & Progress Guarantees (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_fpsq_segmented_queue_memory_bound.py`](./verify_fpsq_segmented_queue_memory_bound.py) — `CHECKS=108`, `OVERALL: ALL PASS`, `CERT_SHA256=f101f78c06880f525c66accad84fa1a72c4a79e18aa09d728f40d03106309ec7`
- **Lean 4.36.0 Module:** [`lean/FpsqSegmentedQueueMemoryBound.lean`](./lean/FpsqSegmentedQueueMemoryBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FPSQ slot bound (4 + 4/B)N matching SCQD's 5N at B=4 and strictly dominating SCQD/LCRQ/LPRQ for B >= 5, plus |ibq| >= k*M progress reserve.

- Verified 108 exact rational slot bounds (4+4/B)N vs SCQD (5N) and LCRQ/LPRQ worst-case R(N-1), plus starvation-free index-block cache invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including fpsq_eq_scqd_at_b4, fpsq_scqd_gap, and fpsq_strict_beats_scqd (ALL_ZERO_BAD)
