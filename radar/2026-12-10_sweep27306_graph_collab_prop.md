# Sweep #27306 — Revisiting Graph Collaborative Filtering: A Propagator-Conditioned Optimization Perspective (`arXiv:2612.09108`, Cycle #3070)

- **Date:** 2026-12-10
- **Paper:** *Revisiting Graph Collaborative Filtering: A Propagator-Conditioned Optimization Perspective*, `arXiv:2612.09108` (`Information Retrieval (cs.IR)`)
- **Contribution:** [#24585 — `contributions/2026-12-10_graph_collab_prop/NOTE.md`](../contributions/2026-12-10_graph_collab_prop/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27211` | **Verifier SHA-256:** `0a23945f5f4df7efa26333185253fc01a9369903b286f4ba224497d1a9de49af`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_collab_prop.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphCollabPropagator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rank-constrained matrix factorization suites over Z Z^T confirming symmetric inner-product trace, pre-learning margin alignment, and nonnegative Gamma_0(P)
- Formalized 20 Init-only Lean 4.36.0 theorems including symmetrized_measurement_trace_two, psd_trace_nonneg_from_z, and triplet_pos_neg_swap_antisym (ALL_ZERO_BAD)
