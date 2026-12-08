# Research Pack: arXiv:2612.11145 (`DegenerateHjbMonotoneComparison`)

- **Paper:** `arXiv:2612.11145` (`math.AP`)
- **Title:** Local monotonicity and comparison without a boundary condition for degenerate Hamilton-Jacobi-Bellman equations
- **Authors:** Xun Zhu
- **Sweep / Cycle:** `SW=19942` / `Cycle #1935` / `OPP-2026-12-08-19972`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural ordering and barrier inequalities for Xun Zhu's degenerate Hamilton-Jacobi-Bellman comparison principle without boundary conditions: minimal monotone viscosity solution ordering $\underline u \le w$, comparison propagation $\underline u(0, x) \le \overline u(0, x) \implies \underline u \le \overline u$, quadratic doubling-of-variables penalization $\frac{|x - y|^2}{2\varepsilon} + \eta t \ge 0$, degenerate diffusion power positivity $A_0 x^\alpha > 0, B_0 x^\beta > 0$ on $x > 0$, and monotone barrier differences on discrete spatial grids in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_degenerate_hjb_monotone_comparison.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/DegenerateHjbMonotoneComparison.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
