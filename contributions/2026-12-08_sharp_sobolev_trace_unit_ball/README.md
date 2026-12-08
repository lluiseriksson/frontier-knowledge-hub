# Research Pack: arXiv:2612.10882 (`SharpSobolevTraceUnitBall`)

- **Paper:** `arXiv:2612.10882` (`math.AP`)
- **Title:** A sharp Sobolev trace inequality in the unit ball
- **Authors:** Yimei Li
- **Sweep / Cycle:** `SW=19957` / `Cycle #1950` / `OPP-2026-12-08-19987`

## Summary of Exact-Q & Constructive Lean Content
We formalize the spectral Dirichlet-to-Neumann (DN) identities, convex polarization energy drop, and unit-ball Sobolev trace bounds of Yimei Li (`thm:main`, `cor:ball`, `lem:spectral-kernel`, `lem:spectral-estimates`): integer DN eigenvalues $\Lambda Y_k = k Y_k$ on $\mathbb{S}^n$, the absolute-value energy contraction $\langle |u|, \Lambda |u| \rangle \le \langle u, \Lambda u \rangle$ (`eq:absolute-value`) driven by nonnegative harmonic Green/Poisson kernels, the boundary moment identity $e \cdot V_0 = \langle (e \cdot \xi) u, \Lambda u \rangle - \frac{1}{2} \int (e \cdot \xi) u^2$ with center-of-mass norm ceiling $|V_0| \le \langle u, \Lambda u \rangle$, and rational balanced-trace inequalities on $B^3$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_sharp_sobolev_trace_unit_ball.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/SharpSobolevTraceUnitBall.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
