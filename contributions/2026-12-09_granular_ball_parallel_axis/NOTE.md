# LDP-GB-MST: A Granular Ball MST Clustering Algorithm for Large-Scale Datasets (`arXiv:2612.11072`)

- **Cycle:** `#2298` | **Contrib:** `#19644` | **Sweep:** `#21640`
- **Opportunity ID:** `OPP-2026-12-09-21670`
- **Domain:** `Granular Ball Clustering & Minimum Spanning Trees (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_granular_ball_parallel_axis.py`](./verify_granular_ball_parallel_axis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1657d586f1d4bd079e276b8dc68bd5651b890de94da936081332271e9e615364`
- **Lean 4.36.0 Module:** [`lean/GranularBallParallelAxis.lean`](./lean/GranularBallParallelAxis.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies granular ball parallel-axis centroid scatter law 2*((a-x)^2 + (b-x)^2) = (a-b)^2 + (a+b-2*x)^2 and density-inflated ED bounds.

- Verified 3 exact-Q granular ball Steiner parallel-axis scatter identities and effective-distance ED bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pairSpread2_parallel_axis, pairSpread2_ge_centroid, and edScale_le_max (ALL_ZERO_BAD)
