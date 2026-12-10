# Sweep #27835 — Capacitance-controlled dielectric dephasing in topological-insulator films (`arXiv:2612.08913`, Cycle #3154)

- **Date:** 2026-12-10
- **Paper:** *Capacitance-controlled dielectric dephasing in topological-insulator films*, `arXiv:2612.08913` (`Mesoscale and Nanoscale Physics (cond-mat.mes-hall)`)
- **Contribution:** [#25044 — `contributions/2026-12-10_dielectric_dephasing_ti/NOTE.md`](../contributions/2026-12-10_dielectric_dephasing_ti/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27740` | **Verifier SHA-256:** `15b4df3aa08f1967bb0925565c414f009850fae3204288fbf5a339417e746a1d`
- **Verification:** **CLEAN PASS** — `python -W error verify_dielectric_dephasing_ti.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DielectricDephasingTi.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dielectric bilayer suites confirming rationalized coth^2 - csch^2 = 1, Mobius endpoint interpolation, and K_m sum-of-squares SPD positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including rational_hyperbolic_pythagorean, km_eigenvalue_product_one, and km_quadratic_form_sum_sq (ALL_ZERO_BAD)
