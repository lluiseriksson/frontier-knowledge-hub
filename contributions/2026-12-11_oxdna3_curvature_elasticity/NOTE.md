# oxDNA3: Introducing sequence-dependent curvature and elasticity into a coarse-grained DNA model (`arXiv:2612.17236`)

- **Cycle:** `#3538` | **Contrib:** `#27653` | **Sweep:** `#30889`
- **Opportunity ID:** `OPP-2026-12-11-30349`
- **Domain:** `Soft Condensed Matter (cond-mat.soft); Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Biological Physics (physics.bio-ph)`
- **Python Verifier (`-W error`):** [`verify_oxdna3_curvature_elasticity.py`](./verify_oxdna3_curvature_elasticity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b724d7a866ab33f68ef9f32ab0985bc6540beee52b8518e7d1e2fc9ac09391f2`
- **Lean 4.36.0 Module:** [`OxDna3CurvatureElasticity.lean`](./OxDna3CurvatureElasticity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies oxDNA3 C1-smooth piecewise quadratic potential splicing equations: harmonic boundary coefficients b^low & r^{c,low} (eq:bl_f2, eq:rcl_f2), angular modulation b = a*dt*/(dt_c - dt*) (eq:b_f4), and sequence-dependent thermodynamic MSE (eq:thermocost).

- Verified 3 exact-Q DNA-mechanics suites confirming exact value & derivative continuity across C1 potential splices and thermodynamic cost conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including f2_splice_value_derivative_algebra, angular_mod_splice_derivative, and elastic_energy_quadratic_nonneg (ALL_ZERO_BAD)
