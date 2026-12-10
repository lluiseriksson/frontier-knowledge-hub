# On the Exponential Decay to an Equilibrium for Non-Newtonian Compressible Fluids (`arXiv:2612.09255`)

- **Cycle:** `#3033` | **Contrib:** `#24548` | **Sweep:** `#27269`
- **Opportunity ID:** `OPP-2026-12-10-27174`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_nonnewtonian_decay.py`](./verify_nonnewtonian_decay.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=20e57e7907cda943162609fa1ceba14cec9d17008c5a720d0fad6d59c7227014`
- **Lean 4.36.0 Module:** [`NonNewtonianFluidDecay.lean`](./NonNewtonianFluidDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies periodic finite-volume continuity mass conservation toward equilibrium rho_s eq:i1 / eq:i6, convex Carreau stress subdifferential monotonicity (S(d1) - S(d2))*(d1 - d2) >= 0 eq:i3 / eq:i5, and discrete Lyapunov geometric contraction E_{k+1} <= (1 - c)*E_k eq:i7.

- Verified 3 exact-Q suites covering discrete mass flux conservation, Carreau monotone power-law stress, and geometric Lyapunov contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including carreau_quad_doubled_nonneg, cubic_monotone_doubled_nonneg, and periodic_mass_conserved (ALL_ZERO_BAD)
