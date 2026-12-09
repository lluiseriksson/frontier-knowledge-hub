# Efficient Solvers for Linear Matrix Equations arising from PDEs (`arXiv:2612.11079`)

- **Cycle:** `#2295` | **Contrib:** `#19641` | **Sweep:** `#21637`
- **Opportunity ID:** `OPP-2026-12-09-21667`
- **Domain:** `Linear Matrix Equations & PDE Solvers (math.NA)`
- **Python Verifier (`-W error`):** [`verify_sylvester_pde_kron_solver.py`](./verify_sylvester_pde_kron_solver.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e2e0513fd30f6720fe2b5caff6595b28badc71f9795463fdec097e070c358f4`
- **Lean 4.36.0 Module:** [`lean/SylvesterPdeKronSolver.lean`](./lean/SylvesterPdeKronSolver.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sylvester Kronecker-sum factorization a*x + x*b - f = (a + b)*x - f, unique solution separation, and spectral norm denominator bounds.

- Verified 3 exact-Q 2x2 Sylvester PDE matrix equations and spectral Frobenius separation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including sylvRes_factored, sylvRes_diff_sol, and matVecProd_eq_kron (ALL_ZERO_BAD)
