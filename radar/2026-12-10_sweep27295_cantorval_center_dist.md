# Sweep #27295 — Center of Distances of Geometric Cantorvals (`arXiv:2612.09143`, Cycle #3059)

- **Date:** 2026-12-10
- **Paper:** *Center of Distances of Geometric Cantorvals*, `arXiv:2612.09143` (`Metric Geometry (math.MG)`)
- **Contribution:** [#24574 — `contributions/2026-12-10_cantorval_center_dist/NOTE.md`](../contributions/2026-12-10_cantorval_center_dist/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27200` | **Verifier SHA-256:** `6fcbce93c06049b0dd04aaca43d270d74d03d4543b4f08b27204e776b8d69059`
- **Verification:** **CLEAN PASS** — `python -W error verify_cantorval_center_dist.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CantorvalCenterDist.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites confirming (q^2, q-q^2) gaps for q in [1/3, 0.474], forbidden interval (5/18, 7/18) at q=1/3, and F_3/F_5 endpoint widths
- Formalized 20 Init-only Lean 4.36.0 theorems including subinterval_gap_nonempty, f3_width_identity, and cantorval_overlap_chain_head (ALL_ZERO_BAD)
