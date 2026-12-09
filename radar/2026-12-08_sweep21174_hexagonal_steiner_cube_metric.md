# Sweep #21174 — Optimal Steiner Trees under the Hexagonal Metric (`arXiv:2612.11126`, Cycle #2277)

- **Date:** 2026-12-08
- **Paper:** *Optimal Steiner Trees under the Hexagonal Metric*, `arXiv:2612.11126` (`Computational Geometry & Hexagonal Steiner Trees (cs.CG)`)
- **Contribution:** [#19213 — `contributions/2026-12-08_hexagonal_steiner_cube_metric/NOTE.md`](../contributions/2026-12-08_hexagonal_steiner_cube_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21204` | **Verifier SHA-256:** `a5e86b9f26734c21111ffa86c87fa81656ad7396a67d5387e526a8c459a336b0`
- **Verification:** **CLEAN PASS** — `python -W error verify_hexagonal_steiner_cube_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HexagonalSteinerCubeMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hexagonal Steiner 3-terminal cube-metric configurations satisfying 2*st_len >= sum of pairwise distances
- Formalized 20 Init-only Lean 4.36.0 theorems including cubeZ_sub, hexFirstOctant_l1_half, and cubeSum_zero (ALL_ZERO_BAD)
