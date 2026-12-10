# Immersa.jl: an auto-differentiable 2D/3D fluid-structure interaction solver (`arXiv:2612.15431`)

- **Cycle:** `#3412` | **Contrib:** `#26782` | **Sweep:** `#29873`
- **Opportunity ID:** `OPP-2026-12-10-29778`
- **Domain:** `Fluid Dynamics (physics.flu-dyn); Computational Physics (physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_immersa_ibpm_fsi_solver.py`](./verify_immersa_ibpm_fsi_solver.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7d427a1930cdc8a8c235eea05fe44c2eeae3f4d1ad2fce474a02f07caea8894c`
- **Lean 4.36.0 Module:** [`ImmersaIbpmFsiSolver.lean`](./ImmersaIbpmFsiSolver.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies IBPM discrete Dirac kernel partition of unity, zero 1st moment & exact spread/interp adjointness <E u, f> = <u, E^T f>, staggered MAC divergence-free constraint D u = 0, and forward-mode AD dual-number exact drag derivative C_D'(2/5) = 12/5.

- Verified 3 exact-Q FSI-AD suites confirming IB partition of unity & spread-interp adjointness, MAC divergence-free velocity projection, and forward AD dual arithmetic
- Formalized 20 Init-only Lean 4.36.0 theorems including ib_hat_first_moment_zero, ib_spread_interp_adjoint, and central_fd_quadratic_exact (ALL_ZERO_BAD)
