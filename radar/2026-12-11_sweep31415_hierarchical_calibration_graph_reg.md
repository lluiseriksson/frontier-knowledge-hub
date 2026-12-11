# Sweep #31415 — Hierarchical Calibration via Graph Regularization (`arXiv:2612.17083`, Cycle #3619)

- **Date:** 2026-12-11
- **Paper:** *Hierarchical Calibration via Graph Regularization*, `arXiv:2612.17083` (`Statistics Methodology (stat.ME)`)
- **Contribution:** [#28084 — `contributions/2026-12-11_hierarchical_calibration_graph_reg/NOTE.md`](../contributions/2026-12-11_hierarchical_calibration_graph_reg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30430` | **Verifier SHA-256:** `303818d3b148d3fb89fafba13486de0c438ef27ea7c14ef8bcb6daa3ba85ca41`
- **Verification:** **CLEAN PASS** — `python -W error verify_hierarchical_calibration_graph_reg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HierarchicalCalibrationGraphReg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q biostatistics suites confirming piecewise ReLU spline identities, Laplacian shrinkage quadratic forms, and exact finite-sample error bound evaluation
- Formalized 20 Init-only Lean 4.36.0 theorems including leaf_parent_shrinkage_diff, hinge_partition_above_knot, and error_bound_shrinks_with_nmin (ALL_ZERO_BAD)
