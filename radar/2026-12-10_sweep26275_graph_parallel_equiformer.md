# Sweep #26275 — Preserving Attention Normalization and Atomic Forces in Graph-Parallel Equiformer (`arXiv:2612.09504`, Cycle #2929)

- **Date:** 2026-12-10
- **Paper:** *Preserving Attention Normalization and Atomic Forces in Graph-Parallel Equiformer*, `arXiv:2612.09504` (`Distributed Computing & Geometric Equivariance (cs.DC; cs.GR)`)
- **Contribution:** [#23694 — `contributions/2026-12-10_graph_parallel_equiformer/NOTE.md`](../contributions/2026-12-10_graph_parallel_equiformer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26180` | **Verifier SHA-256:** `13fe486d0f55fef4448fa81067421481ae787ef58d0d8fcdd5405a762b32cf32`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_parallel_equiformer.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphParallelEquiformer.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3-rank distributed attention, uneven-batch DDP invariance, and SO(3, Q) central force-work conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including softmax_shift_invariance_2_cleared, adjoint_bilinear_transpose_2x2, and rotation_345_force_work_invariance (ALL_ZERO_BAD)
