# Explicit Robin Green's Functions for the Laplace Equation on Annuli and Spherical Shells (`arXiv:2612.10199`)

- **Cycle:** `#2657` | **Contrib:** `#21892` | **Sweep:** `#24223`
- **Opportunity ID:** `OPP-2026-12-09-24128`
- **Domain:** `Analysis of PDEs, Elliptic Green Functions & Boundary Value Problems (math.AP)`
- **Python Verifier (`-W error`):** [`verify_robin_shell_green_convergence.py`](./verify_robin_shell_green_convergence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43ef25d2d2674a04a998f085fcbe2a66a8f55e6ee49180c9f6c34217faa8971f`
- **Lean 4.36.0 Module:** [`lean/RobinShellGreenConvergence.lean`](./lean/RobinShellGreenConvergence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies radial annulus contraction factor q = max(R1/r0, r0/R2) < 1, geometric-mean minimization r0^2 = R1*R2, and Robin constant-flux sum.

- Verified 3 exact-Q annulus contraction factor q < 1, geometric-mean optimality (q_opt = 1/2), and Robin radial flux operator checks
- Formalized 20 Init-only Lean 4.36.0 theorems including contraction_strictly_lt_one, geometric_defect_zero_at_mean, and robin_const_sum (ALL_ZERO_BAD)
