# Thermal Envelopes for Quantum Fisher Information: Static-Correlator Bounds and Thermodynamic Applications (`arXiv:2612.10986`)

- **Cycle:** `#1926` | **Contrib:** `#18437` | **Sweep:** `#19933`
- **Opportunity ID:** `OPP-2026-12-08-19963`
- **Domain:** `Quantum Metrology & Statistical Mechanics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_thermal_qfi_static_correlator_envelopes.py`](./verify_thermal_qfi_static_correlator_envelopes.py) — `CHECKS=58`, `OVERALL: ALL PASS`, `CERT_SHA256=8d347c4eb737b986675cb0bbb4f951cac42ff9421d86cafd709d3d9c5019f625`
- **Lean 4.36.0 Module:** [`lean/ThermalQfiStaticCorrelatorEnvelopes.lean`](./lean/ThermalQfiStaticCorrelatorEnvelopes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives tight concave/convex envelopes Var_Q <= (1/4) F_Q <= Var_beta F(s_A) <= min(Var_beta, 3 Var_Q) and joint lower kernel r < Lambda(r) < 3r using static thermal correlators.

- Verified 58 exact-Q static-correlator hyperbolic identities at rational exp(2u) and sharp Taylor-bracketed Falk-Bruch bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for hyperbolic Pythagorean identities, Lambda second-derivative bracket 2880/7, and marginal variance bounds (ALL_ZERO_BAD)
