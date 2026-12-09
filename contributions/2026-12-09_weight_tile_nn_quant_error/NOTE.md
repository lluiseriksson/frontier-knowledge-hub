# One Model, Every Size: Training-Free Compression with Weight Tiles as Random Points (`arXiv:2612.10995`)

- **Cycle:** `#2329` | **Contrib:** `#19675` | **Sweep:** `#21671`
- **Opportunity ID:** `OPP-2026-12-09-21701`
- **Domain:** `Training-Free Weight-Tile Model Compression (cs.LG, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_weight_tile_nn_quant_error.py`](./verify_weight_tile_nn_quant_error.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9142226340a26b70d7b687a175f13ea9a24b1a674c1569c593cce751170f8426`
- **Lean 4.36.0 Module:** [`lean/WeightTileNnQuantError.lean`](./lean/WeightTileNnQuantError.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euclidean nearest-neighbor tile reconstruction identity and Lagrange optimal projection error ||c||^2*||w||^2 - <w,c>^2 = (w1*c2 - w2*c1)^2 >= 0.

- Verified 3 exact-Q 2D weight-tile compression residuals confirming optimal scaling error equals Lagrange determinant quotient
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_id, cauchy_schwarz_tile, and tileErr_expand (ALL_ZERO_BAD)
