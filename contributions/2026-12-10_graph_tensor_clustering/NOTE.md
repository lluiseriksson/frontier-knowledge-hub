# Graph-Regularized Deep Tensor Decomposition for Multi-View Clustering (`arXiv:2612.09125`)

- **Cycle:** `#3066` | **Contrib:** `#24581` | **Sweep:** `#27302`
- **Opportunity ID:** `OPP-2026-12-10-27207`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_graph_tensor_clustering.py`](./verify_graph_tensor_clustering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d17f150cb75613743aad8653773ba2220350dbd15db07f64d0d744a8505aa56c`
- **Lean 4.36.0 Module:** [`GraphTensorClustering.lean`](./GraphTensorClustering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies graph Laplacian trace equality tr(H L H^T) = 1/2 sum W_{ij} ||h_i - h_j||^2 eq:regularizer, rank-2 CP Frobenius reconstruction eq:reconloss, and KKT simplex weight optimality prop:monotone.

- Verified 3 exact-Q tensor and graph-regularization suites confirming exact Dirichlet trace identity, CP reconstruction residual positivity, and optimal inverse-view weighting
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_two_node_identity, dirichlet_term_nonneg, and harmonic_mean_dominates_unif_gap (ALL_ZERO_BAD)
