# Sweep #18209 — Nonlocal Vanishing Viscosity Rates via Adjoint Method (`arXiv:2612.09142`, Cycle #1537)

- **Date:** 2026-12-08
- **Paper:** *Vanishing viscosity rates via the nonlinear adjoint method*, `arXiv:2612.09142` (`Partial Differential Equations / Nonlocal Hamilton-Jacobi & Viscosity Limits (math.AP)`)
- **Contribution:** [#17037 — `contributions/2026-12-08_nonlocal_hj_adjoint_rates/NOTE.md`](../contributions/2026-12-08_nonlocal_hj_adjoint_rates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18239` | **Lemma ID:** `LEM-2026-12-08-333316896`
- **Verification:** **CLEAN PASS** — python -W error verify_nonlocal_hj_adjoint_rates.py -> CHECKS=52/52, OVERALL: ALL PASS; lean -DwarningAsError=true NonlocalHjAdjointRates.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `9c263424208bb65d4b643a3eb267c4f5feb815c967984991bdba29cad0f14c45`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact polynomial Q[x] verification of nonlocal carre du champ Gamma(u,v) compensator cancellation and Bochner identity for asymmetric kernels K
Exact subcritical fractional exponent p_s = 1/(2s - 1), Young interpolation pairs, and sharp L^p convergence rate min{1, (p+1)/(2sp)} beating naive interpolation
Exact discrete backward adjoint Markov probability conservation (sum rho = 1, rho >= 0) and duality integration identity
