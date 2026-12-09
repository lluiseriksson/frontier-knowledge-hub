# Sweep #21671 — One Model, Every Size: Training-Free Compression with Weight Tiles as Random Points (`arXiv:2612.10995`, Cycle #2329)

- **Date:** 2026-12-09
- **Paper:** *One Model, Every Size: Training-Free Compression with Weight Tiles as Random Points*, `arXiv:2612.10995` (`Training-Free Weight-Tile Model Compression (cs.LG, cs.CL)`)
- **Contribution:** [#19675 — `contributions/2026-12-09_weight_tile_nn_quant_error/NOTE.md`](../contributions/2026-12-09_weight_tile_nn_quant_error/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21701` | **Verifier SHA-256:** `9142226340a26b70d7b687a175f13ea9a24b1a674c1569c593cce751170f8426`
- **Verification:** **CLEAN PASS** — `python -W error verify_weight_tile_nn_quant_error.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeightTileNnQuantError.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2D weight-tile compression residuals confirming optimal scaling error equals Lagrange determinant quotient
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_id, cauchy_schwarz_tile, and tileErr_expand (ALL_ZERO_BAD)
