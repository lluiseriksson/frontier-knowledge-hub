# Ergoregion Mergers in a New Light: Five-Dimensional Myers-Perry Binaries (`arXiv:2612.11449`)

- **Cycle:** `#2136` | **Contrib:** `#18802` | **Sweep:** `#20588`
- **Opportunity ID:** `OPP-2026-12-08-20618`
- **Domain:** `5D Black Hole Binaries & Ergoregion Mergers (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_myers_perry_ergoregion_axis_bounds.py`](./verify_myers_perry_ergoregion_axis_bounds.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=8cbc76ae7f970e4438daaf8d5e5ae9423e213b73b06f0b7d5508badf55ad6cee`
- **Lean 4.36.0 Module:** [`lean/MyersPerryErgoregionAxisBounds.lean`](./lean/MyersPerryErgoregionAxisBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies axis harmonic inequality d_mid = d_ax + (alpha - beta)^2 / 2 >= d_ax and exact convex vertex decomposition A + (1-A+B)/2 + (1-A-B)/2 = 1.

- Verified 5 exact-Q Myers-Perry binary axis gaps and admissible spin-parameter convex vertex decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including dMid2_eq_dAx2_plus_sq, dMid2_ge_dAx2, and wSum2_eq_two (ALL_ZERO_BAD)
