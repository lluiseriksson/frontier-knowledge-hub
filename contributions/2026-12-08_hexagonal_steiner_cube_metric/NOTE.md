# Optimal Steiner Trees under the Hexagonal Metric (`arXiv:2612.11126`)

- **Cycle:** `#2277` | **Contrib:** `#19213` | **Sweep:** `#21174`
- **Opportunity ID:** `OPP-2026-12-08-21204`
- **Domain:** `Computational Geometry & Hexagonal Steiner Trees (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_hexagonal_steiner_cube_metric.py`](./verify_hexagonal_steiner_cube_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a5e86b9f26734c21111ffa86c87fa81656ad7396a67d5387e526a8c459a336b0`
- **Lean 4.36.0 Module:** [`lean/HexagonalSteinerCubeMetric.lean`](./lean/HexagonalSteinerCubeMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hexagonal cube-coordinate conservation x + y + z = 0, additive/homothety norm laws, and 3-terminal Steiner vs MST slack bounds.

- Verified 3 exact-Q hexagonal Steiner 3-terminal cube-metric configurations satisfying 2*st_len >= sum of pairwise distances
- Formalized 20 Init-only Lean 4.36.0 theorems including cubeZ_sub, hexFirstOctant_l1_half, and cubeSum_zero (ALL_ZERO_BAD)
