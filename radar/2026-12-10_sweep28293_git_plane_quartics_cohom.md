# Sweep #28293 — The space of GIT-stable plane quartic curves: cohomology ring, natural maps and comparison with nodal quartics (`arXiv:2612.08882`, Cycle #3167)

- **Date:** 2026-12-10
- **Paper:** *The space of GIT-stable plane quartic curves: cohomology ring, natural maps and comparison with nodal quartics*, `arXiv:2612.08882` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25422 — `contributions/2026-12-10_git_plane_quartics_cohom/NOTE.md`](../contributions/2026-12-10_git_plane_quartics_cohom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28198` | **Verifier SHA-256:** `eb0887d09ad6b95dd7d869e4e50507b1760deac58c4269efb7078a8b0baf1a6c`
- **Verification:** **CLEAN PASS** — `python -W error verify_git_plane_quartics_cohom.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GitPlaneQuarticsCohom.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact cohomology-ring suites confirming zero Euler characteristic of U/C^x, genus-3 moduli dim 6, and graded skew-commutativity of k_7, k'
- Formalized 20 Init-only Lean 4.36.0 theorems including quartic_euler_char_zero, sym4_moduli_dimension_six, and serre_tate_twist_additive (ALL_ZERO_BAD)
