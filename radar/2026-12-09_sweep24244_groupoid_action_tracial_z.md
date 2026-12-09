# Sweep #24244 — Tracial Z-stability and almost elementariness of groupoids (`arXiv:2612.10141`, Cycle #2678)

- **Date:** 2026-12-09
- **Paper:** *Tracial Z-stability and almost elementariness of groupoids*, `arXiv:2612.10141` (`Operator Algebras, Transformation Groupoids & Tracial Z-Stability (math.OA)`)
- **Contribution:** [#21913 — `contributions/2026-12-09_groupoid_action_tracial_z/NOTE.md`](../contributions/2026-12-09_groupoid_action_tracial_z/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24149` | **Verifier SHA-256:** `16ae50157eacc96439a020f841494e598d0c79be08a4fcefd0f9dea49510eed8`
- **Verification:** **CLEAN PASS** — `python -W error verify_groupoid_action_tracial_z.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GroupoidActionTracialZ.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite transformation groupoid axiom suites (free 3-cycle, fixed-point 4-element, Z/2xZ/2 involutions) and isotropy counts
- Formalized 20 Init-only Lean 4.36.0 theorems including transformation_left_inverse_rng, isotropy_iff_zero_shift, and bisection_inclusion_exclusion_bound (ALL_ZERO_BAD)
