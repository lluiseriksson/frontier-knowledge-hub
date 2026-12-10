# Revisiting Graph Collaborative Filtering: A Propagator-Conditioned Optimization Perspective (`arXiv:2612.09108`)

- **Cycle:** `#3070` | **Contrib:** `#24585` | **Sweep:** `#27306`
- **Opportunity ID:** `OPP-2026-12-10-27211`
- **Domain:** `Information Retrieval (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_graph_collab_prop.py`](./verify_graph_collab_prop.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a23945f5f4df7efa26333185253fc01a9369903b286f4ba224497d1a9de49af`
- **Lean 4.36.0 Module:** [`GraphCollabPropagator.lean`](./GraphCollabPropagator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symmetrized bilinear triplet measurement trace eq:pco_measurement, pre-learning expectation margin eq:margin_prior, and early row-wise gradient pressure eq:row_pressure.

- Verified 3 exact-Q rank-constrained matrix factorization suites over Z Z^T confirming symmetric inner-product trace, pre-learning margin alignment, and nonnegative Gamma_0(P)
- Formalized 20 Init-only Lean 4.36.0 theorems including symmetrized_measurement_trace_two, psd_trace_nonneg_from_z, and triplet_pos_neg_swap_antisym (ALL_ZERO_BAD)
