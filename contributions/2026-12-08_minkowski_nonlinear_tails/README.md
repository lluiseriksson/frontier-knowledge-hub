# Cycle #2011 — Nonlinear Minkowski Gravitational Tails & Regge–Wheeler Operator (`arXiv:2612.11693`)

- **Paper:** Andrzej Rostworowski, *Nonlinear gravitational tails of Minkowski spacetime: mimickers, spacetime formulae, and the curvature origin of second-order black hole tails*, [`arXiv:2612.11693`](https://arxiv.org/abs/2612.11693) (`gr-qc`).
- **Verification scripts:**
  - Zero-float exact rational differential/polynomial verifier: [`verify_minkowski_nonlinear_tails.py`](./verify_minkowski_nonlinear_tails.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/MinkowskiNonlinearTails.lean`](./lean/MinkowskiNonlinearTails.lean)

## Verified Core Results
1. **Regge–Wheeler Radial Annihilation of Static Modes (`eq:LofF`, `eq:master`):** On spherical multipole $\ell \ge 1$, the differential operator $\mathcal{L}_\ell[F_k(u)/r^k] = -2k F_k'(u)/r^{k+1} + [\ell(\ell+1) - k(k+1)] F_k(u)/r^{k+2}$ vanishes on the centrifugal $1/r^{k+2}$ term precisely when $k = \ell$, factoring $\ell(\ell+1) - k(k+1) = (\ell - k)(\ell + k + 1)$.
2. **Exact Null-Coordinate Retarded Tail Polynomials (`eq:forms`, `eq:mimicPhi`):** With light-cone coordinates $v = t + r$, $u = t - r$ ($v - u = 2r$), algebraic verification confirms exact identity of $\mathcal{F}_0 = (v-u)^3/(vu)^3$, $\mathcal{F}_1 = (v-u)^3(v+u)/(vu)^4$, exact action $\mathcal{L}_2[(v-u)^3/(vu)^3]$ for quadrupole $\ell = 2$ tail asymptotics, and vanishing of $\mathcal{F}_0$ along the origin $r = 0$ ($v = u$).
