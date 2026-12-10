# Sweep #27302 — Graph-Regularized Deep Tensor Decomposition for Multi-View Clustering (`arXiv:2612.09125`, Cycle #3066)

- **Date:** 2026-12-10
- **Paper:** *Graph-Regularized Deep Tensor Decomposition for Multi-View Clustering*, `arXiv:2612.09125` (`Machine Learning (cs.LG)`)
- **Contribution:** [#24581 — `contributions/2026-12-10_graph_tensor_clustering/NOTE.md`](../contributions/2026-12-10_graph_tensor_clustering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27207` | **Verifier SHA-256:** `d17f150cb75613743aad8653773ba2220350dbd15db07f64d0d744a8505aa56c`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_tensor_clustering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphTensorClustering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tensor and graph-regularization suites confirming exact Dirichlet trace identity, CP reconstruction residual positivity, and optimal inverse-view weighting
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_two_node_identity, dirichlet_term_nonneg, and harmonic_mean_dominates_unif_gap (ALL_ZERO_BAD)
