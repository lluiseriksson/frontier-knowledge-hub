# Sweep #18215 — Global Overhanging Vortical Water Wave Branches with Variable Period (`arXiv:2612.09236`, Cycle #1543)

- **Date:** 2026-12-08
- **Paper:** *Branches of water waves with variable period on the vortical flow with critical layers*, `arXiv:2612.09236` (`Partial Differential Equations / Fluid Mechanics & Global Bifurcation (math.AP)`)
- **Contribution:** [#17043 — `contributions/2026-12-08_vortical_water_waves_period_branch/NOTE.md`](../contributions/2026-12-08_vortical_water_waves_period_branch/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18245` | **Lemma ID:** `LEM-2026-12-08-333316902`
- **Verification:** **CLEAN PASS** — python -W error verify_vortical_water_waves_period_branch.py -> CHECKS=254/254, OVERALL: ALL PASS; lean -DwarningAsError=true VorticalWaterWavesPeriodBranch.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `ccb2c0fcc69056c99eb040077de7d9f3c917b958b4f72b3ba1fa35eb0e764c2e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact polynomial harmonic & scaled Cauchy-Riemann verification V_x = -kappa*U_y, V_y = kappa*U_x with Jacobian metric invariant m = y_U^2 + kappa^2*y_V^2 = kappa*detJ > 0
Exact mean-depth freedom verification kappa = Lambda/(2*w0), conformal case kappa = 1 <-> w0 = Lambda/2, and Frechet derivative kappa'(v) = -kappa*v0/w0
Exact constant-vorticity laminar critical-layer Hamiltonian invariants and Lemma 3.10 dispersion relation sigma(0) = -R_hat'(d) / Psi_y(d)
