# Sweep #23712 — AutoResearch Arena: An Evidence-Linked Benchmark for Auto-research Agents (`arXiv:2612.10395`, Cycle #2591)

- **Date:** 2026-12-09
- **Paper:** *AutoResearch Arena: An Evidence-Linked Benchmark for Auto-research Agents*, `arXiv:2612.10395` (`Automated Research Benchmarks, Monotone Traces & Clipped Metrics (cs.AI, cs.SE)`)
- **Contribution:** [#21481 — `contributions/2026-12-09_auto_research_arena_clip_norm/NOTE.md`](../contributions/2026-12-09_auto_research_arena_clip_norm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23617` | **Verifier SHA-256:** `4a6cb0ccc54c250848073fe8b1cf45f717379039dbf974094a6d1c391d341ac2`
- **Verification:** **CLEAN PASS** — `python -W error verify_auto_research_arena_clip_norm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AutoResearchArenaClipNorm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q running-best trace monotonicity, clipped score normalization, and validity fraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including clipped_norm_nonneg, clipped_at_good, and running_best_nondecreasing (ALL_ZERO_BAD)
