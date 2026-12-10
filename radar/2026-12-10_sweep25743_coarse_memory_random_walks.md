# Sweep #25743 — Coarse complexity hides long-lived memory in confined non-commutative random walks (`arXiv:2612.09719`, Cycle #2842)

- **Date:** 2026-12-10
- **Paper:** *Coarse complexity hides long-lived memory in confined non-commutative random walks*, `arXiv:2612.09719` (`Statistical Mechanics & Agent Memory Dynamics, Non-Commutative Random Walks (cs.LG, cond-mat.stat-mech)`)
- **Contribution:** [#23232 — `contributions/2026-12-10_coarse_memory_random_walks/NOTE.md`](../contributions/2026-12-10_coarse_memory_random_walks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25648` | **Verifier SHA-256:** `32dde33b1ae2e93b9bafad306cd6edb46d7d5f57d9e3ef23e709d7ae1a1204c7`
- **Verification:** **CLEAN PASS** — `python -W error verify_coarse_memory_walks.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoarseMemoryRandomWalks.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering tree level sizes, detailed balance under outward bias r=2 (B_M=126), orthogonal lumping error, and coarse gap speedup 63/4
- Formalized 20 Init-only Lean 4.36.0 theorems including cheeger_relaxation_product_bound, coarse_hides_full_gap, and pythag_error_ge_left (ALL_ZERO_BAD)
