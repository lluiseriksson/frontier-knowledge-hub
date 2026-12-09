# Sweep #21637 — Efficient Solvers for Linear Matrix Equations arising from PDEs (`arXiv:2612.11079`, Cycle #2295)

- **Date:** 2026-12-09
- **Paper:** *Efficient Solvers for Linear Matrix Equations arising from PDEs*, `arXiv:2612.11079` (`Linear Matrix Equations & PDE Solvers (math.NA)`)
- **Contribution:** [#19641 — `contributions/2026-12-09_sylvester_pde_kron_solver/NOTE.md`](../contributions/2026-12-09_sylvester_pde_kron_solver/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21667` | **Verifier SHA-256:** `0e2e0513fd30f6720fe2b5caff6595b28badc71f9795463fdec097e070c358f4`
- **Verification:** **CLEAN PASS** — `python -W error verify_sylvester_pde_kron_solver.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SylvesterPdeKronSolver.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 Sylvester PDE matrix equations and spectral Frobenius separation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including sylvRes_factored, sylvRes_diff_sol, and matVecProd_eq_kron (ALL_ZERO_BAD)
