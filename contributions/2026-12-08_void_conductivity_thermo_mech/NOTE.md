# Identifying Void-Driven Conductivity Degradation via Differentiable Electro-Thermo-Mechanical Model Updating (`arXiv:2612.11018`)

- **Cycle:** `#1966` | **Contrib:** `#18477` | **Sweep:** `#19973`
- **Opportunity ID:** `OPP-2026-12-08-20003`
- **Domain:** `Numerical Analysis & Electro-Thermo-Mechanics (math.NA)`
- **Python Verifier (`-W error`):** [`verify_void_conductivity_thermo_mech.py`](./verify_void_conductivity_thermo_mech.py) — `CHECKS=87`, `OVERALL: ALL PASS`, `CERT_SHA256=1329504cf8a445108dedaf83edfb51dc3b714214199aa7d622cdb1d01077f14d`
- **Lean 4.36.0 Module:** [`lean/VoidConductivityThermoMech.lean`](./lean/VoidConductivityThermoMech.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Couples additive logarithmic thermo-elasto-plastic strain decomposition with GTN void yield surfaces and Maxwell conductivity degradation.

- Verified 87 exact-Q GTN zero-pressure yield collapse (1 - q_1 f)^2, additive thermal strain splits, and monotone void conductivity degradation
- Formalized 20 Init-only Lean 4.36.0 theorems including gtnSoftenFactor_expand, totalStrainInc_additive_decomp, and joule_heating_nonneg (ALL_ZERO_BAD)
