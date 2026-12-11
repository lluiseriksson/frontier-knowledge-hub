# Hierarchical Calibration via Graph Regularization (`arXiv:2612.17083`)

- **Cycle:** `#3619` | **Contrib:** `#28084` | **Sweep:** `#31415`
- **Opportunity ID:** `OPP-2026-12-11-30430`
- **Domain:** `Statistics Methodology (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_hierarchical_calibration_graph_reg.py`](./verify_hierarchical_calibration_graph_reg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=303818d3b148d3fb89fafba13486de0c438ef27ea7c14ef8bcb6daa3ba85ca41`
- **Lean 4.36.0 Module:** [`HierarchicalCalibrationGraphReg.lean`](./HierarchicalCalibrationGraphReg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies graph-regularized hierarchical probability calibration (eq:relu, graph_penalty, eq:finite_sample_error_bound): exact continuous hinge-spline knot partition, quadratic Laplacian penalty non-negativity, Gamma posterior shape r + 3/2*|E| - 1, and finite-sample O(1/(kappa*n_min)) error bound.

- Verified 3 exact-Q biostatistics suites confirming piecewise ReLU spline identities, Laplacian shrinkage quadratic forms, and exact finite-sample error bound evaluation
- Formalized 20 Init-only Lean 4.36.0 theorems including leaf_parent_shrinkage_diff, hinge_partition_above_knot, and error_bound_shrinks_with_nmin (ALL_ZERO_BAD)
