# Cycle #2074 — Optimal Transport Feature Alignment Range & Mean Conservation (`arXiv:2612.11624`)

- **Paper:** Tiantian Yang, *Interpretable Multimodal Data Fusion via Optimal Transport Alignment and Feature Graph Embedding*, [`arXiv:2612.11624`](https://arxiv.org/abs/2612.11624) (`cs.LG`, `stat.ME`, `stat.ML`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_optimal_transport_convex_range_preservation.py`](./verify_optimal_transport_convex_range_preservation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/OptimalTransportConvexRangePreservation.lean`](./lean/OptimalTransportConvexRangePreservation.lean)

## Verified Core Results
1. **OT Convex Range Preservation (`proposition:convex-combination`, Corollary):** Exact verification across random bistochastic/marginal-preserving OT transport couplings `P` (`P 1 = a`, `P^T 1 = b`) that every aligned profile `(X P)_{s j}` lies strictly inside `[min_i X_{s i}, max_i X_{s i}]`.
2. **Sample-Wise Mean Preservation (`proposition:meanpreservation`):** Exact check that under uniform source `(1/p_1)` and target `(1/p_2)` marginals, `(1/p_2) sum_j (X_tilde)_{s j} == (1/p_1) sum_i X_{s i}` identically for every sample `s`.
