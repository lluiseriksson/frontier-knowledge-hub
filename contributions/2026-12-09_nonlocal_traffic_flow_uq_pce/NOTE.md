# Uncertainty quantification for nonlocal traffic flow: Sensitivity analysis and polynomial chaos methods (`arXiv:2612.09910`)

- **Cycle:** `#2780` | **Contrib:** `#22800` | **Sweep:** `#25236`
- **Opportunity ID:** `OPP-2026-12-09-25141`
- **Domain:** `Uncertainty Quantification & Conservation Laws, Nonlocal Traffic Flow (math.NA)`
- **Python Verifier (`-W error`):** [`verify_nonlocal_traffic_uq.py`](./verify_nonlocal_traffic_uq.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9f0495551bffa7a1483a5d1357657ba6b487f63dc2e01466cc234c4ab07aa919`
- **Lean 4.36.0 Module:** [`lean/NonlocalTrafficFlowUQ.lean`](./lean/NonlocalTrafficFlowUQ.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Young L^1/L^inf nonlocal convolution conservation (mass=14/5), Legendre PCE variance Parseval identity (577/5040), and Sobol ANOVA (D_tot=1039/3600).

- Verified 3 exact-Q suites covering discrete Young L^1/L^inf flux conservation (mass 14/5), degree-3 Legendre PCE Parseval variance (577/5040), and Sobol ANOVA decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including fluxStep_periodic_3, pceVarCleared_mode1_floor, and youngConv_2term_monotone (ALL_ZERO_BAD)
