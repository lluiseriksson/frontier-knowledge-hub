# Research Pack: arXiv:2612.10930 (`InertialTikhonovStrongConvergence`)

- **Paper:** `arXiv:2612.10930` (`math.OC`)
- **Title:** Strong Convergence without an Eventual Ball Condition: Inertial Tikhonov Dynamics and a Proximal-Gradient Algorithm
- **Authors:** Hong-lu Li, Yi-bin Xiao
- **Sweep / Cycle:** `SW=19949` / `Cycle #1942` / `OPP-2026-12-08-19979`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural parameter regimes and Lyapunov decay bounds of the second-order inertial Tikhonov dynamical system (`thm:boundedness`, `thm:continuous`, `lem:comparison-continuous`): regime (i) $0 \le q < 1, 0 < p \le q + 1, \alpha > 0$, critical regime (ii) $q = 1, 0 < p < 2, \alpha \ge 3$, exact comparison differential factor $\eta t^{-1}$ ($H' + \frac{\eta}{t} H \le \frac{e(t)}{t}$ preserving exponential/polynomial non-positivity), and quadratic strong-convexity Tikhonov gap regularization in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_inertial_tikhonov_strong_convergence.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/InertialTikhonovStrongConvergence.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
