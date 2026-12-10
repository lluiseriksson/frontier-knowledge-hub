# Stable solutions of the Ginzburg--Landau equation (`arXiv:2612.09577`)

- **Cycle:** `#2894` | **Contrib:** `#23659` | **Sweep:** `#26240`
- **Opportunity ID:** `OPP-2026-12-10-26145`
- **Domain:** `Analysis of Partial Differential Equations (math.AP)`
- **Python Verifier (`-W error`):** [`verify_gl_stable_quad.py`](./verify_gl_stable_quad.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=85690288f4b6f33cb2a9d4d4c36a7e5a10bbf719bf858909f3e39fb0cb2c1527`
- **Lean 4.36.0 Module:** [`GinzburgLandauStable.lean`](./GinzburgLandauStable.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ginzburg-Landau vortex radial ODE elimination rules, stress-energy Jacobian squared-Frobenius identities (eq:Z, eq:qstress), and 2x2 Sylvester negative-definiteness bounds with -1/1000 rigidity margin.

- Verified 3 exact-Q suites covering eq:rules radial vortex ODE elimination, Frobenius Jacobian norm identity, and shifted 2x2 negative-definite matrix bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including sylvester_neg_def_nonpos, sylvester_quadratic_identity, and jacobian_trace_det_square_identity (ALL_ZERO_BAD)
