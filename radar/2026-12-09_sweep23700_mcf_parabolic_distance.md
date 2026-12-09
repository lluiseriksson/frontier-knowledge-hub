# Sweep #23700 — Finiteness of Connected Components of the Singular Set for Mean Curvature Flow with Cylindrical Singularities (`arXiv:2612.10428`, Cycle #2579)

- **Date:** 2026-12-09
- **Paper:** *Finiteness of Connected Components of the Singular Set for Mean Curvature Flow with Cylindrical Singularities*, `arXiv:2612.10428` (`Geometric Flows, Mean Curvature Singularities & Parabolic Scaling (math.DG, math.AP)`)
- **Contribution:** [#21469 — `contributions/2026-12-09_mcf_parabolic_distance/NOTE.md`](../contributions/2026-12-09_mcf_parabolic_distance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23605` | **Verifier SHA-256:** `4f04c3d6bcb4b2e51a571d87bbd907bf60df9b90690bee1d19e427206ed48ce7`
- **Verification:** **CLEAN PASS** — `python -W error verify_mcf_parabolic_distance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true McfParabolicDistance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q parabolic distance dilation invariance, Huisken blowup time monotonicity, and metric symmetry checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rescaled_time_before_sing, parabolic_norm_nonneg, and component_sep_nonneg (ALL_ZERO_BAD)
