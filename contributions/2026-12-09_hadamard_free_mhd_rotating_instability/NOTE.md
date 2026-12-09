# Linear Hadamard ill-posedness of the 3D free-boundary incompressible ideal MHD at a rotating equilibrium (`arXiv:2612.10248`)

- **Cycle:** `#2638` | **Contrib:** `#21873` | **Sweep:** `#24204`
- **Opportunity ID:** `OPP-2026-12-09-24109`
- **Domain:** `Analysis of PDEs, Free-Boundary Ideal MHD (math.AP)`
- **Python Verifier (`-W error`):** [`verify_hadamard_free_mhd_rotating_instability.py`](./verify_hadamard_free_mhd_rotating_instability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=76d1d00b5abe4638ee10706c2467615ed050938789adcab532c5507c4cf15c09`
- **Lean 4.36.0 Module:** [`lean/HadamardFreeMhdRotatingInstability.lean`](./lean/HadamardFreeMhdRotatingInstability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stationary rotating equilibrium force balance (u0.grad)u0 + grad P0 = H0.grad H0, interior sub-Alfvenic pressure P0 < 0, and Re(t) sector sign.

- Verified 3 exact-Q Hadamard Re(t) sector nonnegativity, exact stationary MHD force balance residual (0,0,0), and boundary pressure vanishing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including force_balance_exact, pressure_interior_strict_neg, and hadamard_ret_num_pos (ALL_ZERO_BAD)
