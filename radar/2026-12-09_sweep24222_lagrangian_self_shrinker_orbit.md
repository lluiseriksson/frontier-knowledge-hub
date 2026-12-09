# Sweep #24222 — A family of shrinking tori of Lagrangian mean curvature flow (`arXiv:2612.10201`, Cycle #2656)

- **Date:** 2026-12-09
- **Paper:** *A family of shrinking tori of Lagrangian mean curvature flow*, `arXiv:2612.10201` (`Differential Geometry, Lagrangian Mean Curvature Flow (math.DG)`)
- **Contribution:** [#21891 — `contributions/2026-12-09_lagrangian_self_shrinker_orbit/NOTE.md`](../contributions/2026-12-09_lagrangian_self_shrinker_orbit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24127` | **Verifier SHA-256:** `42fd912e2ae35434e45183cae4fa3343b5b5fce73c4cf049bb9a5ae9946c0f35`
- **Verification:** **CLEAN PASS** — `python -W error verify_lagrangian_self_shrinker_orbit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LagrangianSelfShrinkerOrbit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Lagrangian shrinker quotient invariant, Clifford midpoint (R(2)=4), and exact linear slope (n - m)/n checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipse_identity_exact, clifford_midpoint_r, and nr_monotone_when_n_gt_m (ALL_ZERO_BAD)
