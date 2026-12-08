# A sharp Sobolev trace inequality in the unit ball (`arXiv:2612.10882`)

- **Cycle:** `#1950` | **Contrib:** `#18461` | **Sweep:** `#19957`
- **Opportunity ID:** `OPP-2026-12-08-19987`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_sharp_sobolev_trace_unit_ball.py`](./verify_sharp_sobolev_trace_unit_ball.py) — `CHECKS=28`, `OVERALL: ALL PASS`, `CERT_SHA256=2198f17b430ff9695c92c6b9a173f6e113dc6bd71f2c8c8bdaf1fff84afc48d4`
- **Lean 4.36.0 Module:** [`lean/SharpSobolevTraceUnitBall.lean`](./lean/SharpSobolevTraceUnitBall.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Dirichlet-to-Neumann polarization contraction <|u|, Lambda|u|> <= <u, Lambda u>, boundary moment ceiling |V_0| <= <u, Lambda u>, and sharp unit-ball trace bounds.

- Verified 28 exact-Q DN harmonic Green/Poisson kernel contractions, convex polarization drops, and boundary moment identities
- Formalized 20 Init-only Lean 4.36.0 theorems including dn_eigenvalue_spectral_gap, absInt_mul_nonneg_bound, and critical_sobolev_bounds (ALL_ZERO_BAD)
