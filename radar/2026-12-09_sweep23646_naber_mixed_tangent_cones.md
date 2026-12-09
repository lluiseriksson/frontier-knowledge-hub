# Sweep #23646 — Counterexamples to Naber's conjecture on dimension estimates for sets of mixed tangent cones (`arXiv:2612.10589`, Cycle #2525)

- **Date:** 2026-12-09
- **Paper:** *Counterexamples to Naber's conjecture on dimension estimates for sets of mixed tangent cones*, `arXiv:2612.10589` (`Differential Geometry, Ricci Limit Spaces & Mixed Tangent Cones (math.DG)`)
- **Contribution:** [#21415 — `contributions/2026-12-09_naber_mixed_tangent_cones/NOTE.md`](../contributions/2026-12-09_naber_mixed_tangent_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23551` | **Verifier SHA-256:** `177f98c4716d57372af928988a0c6c1364dad27aa04b9b50bd0d823fa80f4833`
- **Verification:** **CLEAN PASS** — `python -W error verify_naber_mixed_tangent_cones.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NaberMixedTangentCones.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q singular strata containment, gluing schedule eps <= b^2 contraction, and Bishop-Gromov volume ratio bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including neck_eps_le_b_sq, mixed_strata_gap_nonneg, and tangent_cone_shift (ALL_ZERO_BAD)
