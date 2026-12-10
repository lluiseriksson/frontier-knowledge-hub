# How squeezing shapes the relations between heat, spin, and photocurrents in open quantum systems (`arXiv:2612.15480`)

- **Cycle:** `#3367` | **Contrib:** `#26302` | **Sweep:** `#29383`
- **Opportunity ID:** `OPP-2026-12-10-29288`
- **Domain:** `Quantum Physics (quant-ph); Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_squeezed_bath_heat_spin_fcs.py`](./verify_squeezed_bath_heat_spin_fcs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b9ce51439cbfbba412a233772169335155299246877d9055f254fe6bd47002dc`
- **Lean 4.36.0 Module:** [`SqueezedBathHeatSpinFcs.lean`](./SqueezedBathHeatSpinFcs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies steady-state Kirchhoff conservation & heat-spin proportionality J_lk = (omega_k/2)*j_{l,k} (eq:kirchhoff, eq:heat_spin_relation), Bogoliubov squeezing identity cosh^2(2r) - sinh^2(2r) = 1 at u = 1/3 giving persistent photocurrent sinh^2(r) = 1/8, and dark-pair suppression.

- Verified 3 exact-Q open quantum transport suites confirming Kirchhoff node conservation, Bogoliubov hyperbolic identity, and dark-pair photocurrent bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including kirchhoff_heat_spin_proportional, bogoliubov_hyperbolic_identity, and spin_current_antisymmetric (ALL_ZERO_BAD)
