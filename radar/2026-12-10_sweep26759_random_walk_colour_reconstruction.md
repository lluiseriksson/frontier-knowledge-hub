# Sweep #26759 — Graph reconstruction from the colours observed along a random walk (`arXiv:2612.09407`, Cycle #2968)

- **Date:** 2026-12-10
- **Paper:** *Graph reconstruction from the colours observed along a random walk*, `arXiv:2612.09407` (`Probability Theory & Random-Walk Graph Reconstruction (math.PR; cs.DM; math.CO)`)
- **Contribution:** [#24113 — `contributions/2026-12-10_random_walk_colour_reconstruction/NOTE.md`](../contributions/2026-12-10_random_walk_colour_reconstruction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26664` | **Verifier SHA-256:** `3eb1906c82c69d44053dbe1f4cdf007ca2a6bec1f30c13ba0b3f0c09e5043933`
- **Verification:** **CLEAN PASS** — `python -W error verify_rw_colour_recon.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RandomWalkColourReconstruction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering stationary colour-pair symmetry, 3-step random-walk trajectory normalization, and n^4 < m^3 collision decay
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_cube_beats_fourth, total_edge_colour_sum_twice, and threshold_witness_27_82 (ALL_ZERO_BAD)
