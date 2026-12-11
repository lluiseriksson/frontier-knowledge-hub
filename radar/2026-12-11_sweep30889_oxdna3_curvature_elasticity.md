# Sweep #30889 — oxDNA3: Introducing sequence-dependent curvature and elasticity into a coarse-grained DNA model (`arXiv:2612.17236`, Cycle #3538)

- **Date:** 2026-12-11
- **Paper:** *oxDNA3: Introducing sequence-dependent curvature and elasticity into a coarse-grained DNA model*, `arXiv:2612.17236` (`Soft Condensed Matter (cond-mat.soft); Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Biological Physics (physics.bio-ph)`)
- **Contribution:** [#27653 — `contributions/2026-12-11_oxdna3_curvature_elasticity/NOTE.md`](../contributions/2026-12-11_oxdna3_curvature_elasticity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30349` | **Verifier SHA-256:** `b724d7a866ab33f68ef9f32ab0985bc6540beee52b8518e7d1e2fc9ac09391f2`
- **Verification:** **CLEAN PASS** — `python -W error verify_oxdna3_curvature_elasticity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OxDna3CurvatureElasticity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q DNA-mechanics suites confirming exact value & derivative continuity across C1 potential splices and thermodynamic cost conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including f2_splice_value_derivative_algebra, angular_mod_splice_derivative, and elastic_energy_quadratic_nonneg (ALL_ZERO_BAD)
