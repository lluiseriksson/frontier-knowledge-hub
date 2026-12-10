# Sweep #29873 — Immersa.jl: an auto-differentiable 2D/3D fluid-structure interaction solver (`arXiv:2612.15431`, Cycle #3412)

- **Date:** 2026-12-10
- **Paper:** *Immersa.jl: an auto-differentiable 2D/3D fluid-structure interaction solver*, `arXiv:2612.15431` (`Fluid Dynamics (physics.flu-dyn); Computational Physics (physics.comp-ph)`)
- **Contribution:** [#26782 — `contributions/2026-12-10_immersa_ibpm_fsi_solver/NOTE.md`](../contributions/2026-12-10_immersa_ibpm_fsi_solver/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29778` | **Verifier SHA-256:** `7d427a1930cdc8a8c235eea05fe44c2eeae3f4d1ad2fce474a02f07caea8894c`
- **Verification:** **CLEAN PASS** — `python -W error verify_immersa_ibpm_fsi_solver.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ImmersaIbpmFsiSolver.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FSI-AD suites confirming IB partition of unity & spread-interp adjointness, MAC divergence-free velocity projection, and forward AD dual arithmetic
- Formalized 20 Init-only Lean 4.36.0 theorems including ib_hat_first_moment_zero, ib_spread_interp_adjoint, and central_fd_quadratic_exact (ALL_ZERO_BAD)
