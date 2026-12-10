# Sweep #27270 — Subdivisions of MV Polytopes and Permutohedra (`arXiv:2612.09254`, Cycle #3034)

- **Date:** 2026-12-10
- **Paper:** *Subdivisions of MV Polytopes and Permutohedra*, `arXiv:2612.09254` (`Combinatorics & Representation Theory (math.CO; math.RT)`)
- **Contribution:** [#24549 — `contributions/2026-12-10_mv_polytopes_subdivisions/NOTE.md`](../contributions/2026-12-10_mv_polytopes_subdivisions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27175` | **Verifier SHA-256:** `12386dea7d95d3198d31c0983e1ad1a3ed15e8759298f445ce20dd1385d4f3c0`
- **Verification:** **CLEAN PASS** — `python -W error verify_mv_polytopes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MVPolytopesSubdivisions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites covering 3-term Plucker minors, S_3 BZ tropical M-inequalities, and A_3 fundamental weight vertices
- Formalized 20 Init-only Lean 4.36.0 theorems including plucker_three_term_points, tropical_plucker_le_left, and active_interval_split_cancel (ALL_ZERO_BAD)
