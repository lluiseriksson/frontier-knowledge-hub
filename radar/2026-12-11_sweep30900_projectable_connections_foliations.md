# Sweep #30900 — Projectable connections (`arXiv:2612.17225`, Cycle #3549)

- **Date:** 2026-12-11
- **Paper:** *Projectable connections*, `arXiv:2612.17225` (`Differential Geometry (math.DG)`)
- **Contribution:** [#27664 — `contributions/2026-12-11_projectable_connections_foliations/NOTE.md`](../contributions/2026-12-11_projectable_connections_foliations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30360` | **Verifier SHA-256:** `c1eb43a4c16121ba0fb7e116a5fd247e959efe637f60ab0f3b356d42a6623543`
- **Verification:** **CLEAN PASS** — `python -W error verify_projectable_connections_foliations.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProjectableConnectionsFoliations.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q differential-geometry suites confirming Christoffel coordinate characterization, flat normal curvature, and codimension-1 clopen dichotomy
- Formalized 20 Init-only Lean 4.36.0 theorems including vertical_rank_identity, dichotomy_compact_empty_complement, and normal_exp_horiz_to_vert_dim (ALL_ZERO_BAD)
