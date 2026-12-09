# AutoResearch Arena: An Evidence-Linked Benchmark for Auto-research Agents (`arXiv:2612.10395`)

- **Cycle:** `#2591` | **Contrib:** `#21481` | **Sweep:** `#23712`
- **Opportunity ID:** `OPP-2026-12-09-23617`
- **Domain:** `Automated Research Benchmarks, Monotone Traces & Clipped Metrics (cs.AI, cs.SE)`
- **Python Verifier (`-W error`):** [`verify_auto_research_arena_clip_norm.py`](./verify_auto_research_arena_clip_norm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4a6cb0ccc54c250848073fe8b1cf45f717379039dbf974094a6d1c391d341ac2`
- **Lean 4.36.0 Module:** [`lean/AutoResearchArenaClipNorm.lean`](./lean/AutoResearchArenaClipNorm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies running-best monotonicity B_i = max_{j<=i} v_j, clipped utility g_t in [0, 1] normalization bounds, and trial validity rate checks.

- Verified 3 exact-Q running-best trace monotonicity, clipped score normalization, and validity fraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including clipped_norm_nonneg, clipped_at_good, and running_best_nondecreasing (ALL_ZERO_BAD)
