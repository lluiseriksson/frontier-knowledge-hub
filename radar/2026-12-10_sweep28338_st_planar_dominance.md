# Sweep #28338 — Planar Straight-line Dominance Drawings of st-Planar Graphs Always Exist (`arXiv:2612.08760`, Cycle #3212)

- **Date:** 2026-12-10
- **Paper:** *Planar Straight-line Dominance Drawings of st-Planar Graphs Always Exist*, `arXiv:2612.08760` (`Computational Complexity / Computational Geometry (cs.CC; cs.CG)`)
- **Contribution:** [#25467 — `contributions/2026-12-10_st_planar_dominance/NOTE.md`](../contributions/2026-12-10_st_planar_dominance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28243` | **Verifier SHA-256:** `36e1a6b86966a604344ecf928b60daecbe46ffa339bb6cf1e5186ba79cb4b0c1`
- **Verification:** **CLEAN PASS** — `python -W error verify_st_planar_dominance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StPlanarDominance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph-drawing suites confirming dominance characterization on chordal and asymmetric st-diamonds, unit grid box separation, and Euler V=4,E=5,F=3
- Formalized 20 Init-only Lean 4.36.0 theorems including dominance_transitive, allowed_square_gap, and face_count_nonneg (ALL_ZERO_BAD)
