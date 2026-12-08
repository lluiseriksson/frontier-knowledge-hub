# Sweep #18672 — Transverse Homoclinic Chaos in 2D and 3D Navier-Stokes (`arXiv:2612.09214`, Cycle #1555)

- **Date:** 2026-12-08
- **Paper:** *The Navier--Stokes equations are chaotic*, `arXiv:2612.09214` (`Partial Differential Equations & Dynamical Systems / Fluid Chaos (math.AP, math.DS)`)
- **Contribution:** [#17405 — `contributions/2026-12-08_navier_stokes_homoclinic_chaos/NOTE.md`](../contributions/2026-12-08_navier_stokes_homoclinic_chaos/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18702` | **Lemma ID:** `LEM-2026-12-08-333316914`
- **Verification:** **CLEAN PASS** — python -W error verify_navier_stokes_homoclinic_chaos.py -> CHECKS=1100/1100, OVERALL: ALL PASS; lean -DwarningAsError=true NavierStokesHomoclinicChaos.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `745fdd8d820c3b652754b849e9140f875d1580fa02e3ed218c27263781c928a6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Kolmogorov flow laminar shear verification u_lam = (sin(n_f y)/(nu n_f^2), 0) balancing viscous damping and forcing with identically zero advection
Exact Fourier-lattice Poisson bracket verification showing parity-shift subspace H = {v(-x,-y)=v(x,y), v(x+pi,y+pi)=v(x,y)} is strictly closed and removes translation degeneracy
Exact stabilized coercivity Newton-Kantorovich discriminant verification (1-Z1)^2 - 4*Y0*Z2 > 0 grounding periodic orbit + transverse homoclinic Smale-Birkhoff chaos
