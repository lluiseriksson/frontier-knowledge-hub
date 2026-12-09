# Jacobi fields and Denjoy dynamics on Aubry--Mather sets (`arXiv:2612.10294`)

- **Cycle:** `#2622` | **Contrib:** `#21857` | **Sweep:** `#24188`
- **Opportunity ID:** `OPP-2026-12-09-24093`
- **Domain:** `Dynamical Systems, Aubry-Mather Theory (math.DS)`
- **Python Verifier (`-W error`):** [`verify_denjoy_jacobi_orbit_fields.py`](./verify_denjoy_jacobi_orbit_fields.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ecaa4f18309791aea91b2f4d1b0ab480894ae9f03fae1ceaa3a5f779c393932c`
- **Lean 4.36.0 Module:** [`lean/DenjoyJacobiOrbitFields.lean`](./lean/DenjoyJacobiOrbitFields.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete symplectic Jacobi Wronskian conservation W_j = W_0, twist map unit Jacobian det DF_phi = 1, and secant-slope Jacobi recurrence.

- Verified 3 exact-Q symplectic Wronskian conservation (-2/3), twist-map area preservation (det=1), and quadratic secant-slope recurrence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including wronskian_conserved, twist_map_det_one, and jacobi_step_linear_add (ALL_ZERO_BAD)
