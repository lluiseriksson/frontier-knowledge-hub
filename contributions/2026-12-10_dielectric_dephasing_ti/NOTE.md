# Capacitance-controlled dielectric dephasing in topological-insulator films (`arXiv:2612.08913`)

- **Cycle:** `#3154` | **Contrib:** `#25044` | **Sweep:** `#27835`
- **Opportunity ID:** `OPP-2026-12-10-27740`
- **Domain:** `Mesoscale and Nanoscale Physics (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_dielectric_dephasing_ti.py`](./verify_dielectric_dephasing_ti.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15b4df3aa08f1967bb0925565c414f009850fae3204288fbf5a339417e746a1d`
- **Lean 4.36.0 Module:** [`DielectricDephasingTi.lean`](./DielectricDephasingTi.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rationalized hyperbolic matrix K_m determinant 1 and SPD spectrum eq:Km, Mobius admittance and bare potential ratio V_tt/V_0 = (1+bz)/(1+az) eq:load/eq:bare-ratio, and FDT dissipation positivity eq:source.

- Verified 3 exact-Q dielectric bilayer suites confirming rationalized coth^2 - csch^2 = 1, Mobius endpoint interpolation, and K_m sum-of-squares SPD positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including rational_hyperbolic_pythagorean, km_eigenvalue_product_one, and km_quadratic_form_sum_sq (ALL_ZERO_BAD)
