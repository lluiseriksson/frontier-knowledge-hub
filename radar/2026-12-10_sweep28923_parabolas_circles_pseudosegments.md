# Sweep #28923 — Cutting Circles and Parabolas into Fewer Pseudosegments (`arXiv:2612.08300`, Cycle #3352)

- **Date:** 2026-12-10
- **Paper:** *Cutting Circles and Parabolas into Fewer Pseudosegments*, `arXiv:2612.08300` (`Combinatorics (math.CO); Computational Geometry (cs.CG)`)
- **Contribution:** [#25937 — `contributions/2026-12-10_parabolas_circles_pseudosegments/NOTE.md`](../contributions/2026-12-10_parabolas_circles_pseudosegments/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28828` | **Verifier SHA-256:** `081490260a210f281469566d878b6cb596e7c17d4ae6d794292d70a7e45fb87e`
- **Verification:** **CLEAN PASS** — `python -W error verify_parabolas_circles_pseudosegments.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParabolasCirclesPseudosegments.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q incidence-geometry suites confirming exponent 13/9 < 3/2, bipartite slab degree bound 543, and quadratic lens splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cutting_exponent_below_three_halves, parabola_pair_two_crossings, and vertical_decomposition_cells (ALL_ZERO_BAD)
