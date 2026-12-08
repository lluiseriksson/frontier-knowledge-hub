# Sweep #20588 — Ergoregion Mergers in a New Light: Five-Dimensional Myers-Perry Binaries (`arXiv:2612.11449`, Cycle #2136)

- **Date:** 2026-12-08
- **Paper:** *Ergoregion Mergers in a New Light: Five-Dimensional Myers-Perry Binaries*, `arXiv:2612.11449` (`5D Black Hole Binaries & Ergoregion Mergers (gr-qc, hep-th)`)
- **Contribution:** [#18802 — `contributions/2026-12-08_myers_perry_ergoregion_axis_bounds/NOTE.md`](../contributions/2026-12-08_myers_perry_ergoregion_axis_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20618` | **Verifier SHA-256:** `8cbc76ae7f970e4438daaf8d5e5ae9423e213b73b06f0b7d5508badf55ad6cee`
- **Verification:** **CLEAN PASS** — `python -W error verify_myers_perry_ergoregion_axis_bounds.py` -> `CHECKS=5`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MyersPerryErgoregionAxisBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 5 exact-Q Myers-Perry binary axis gaps and admissible spin-parameter convex vertex decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including dMid2_eq_dAx2_plus_sq, dMid2_ge_dAx2, and wSum2_eq_two (ALL_ZERO_BAD)
