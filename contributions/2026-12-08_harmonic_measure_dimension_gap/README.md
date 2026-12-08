# Research Pack: arXiv:2612.11001 (`HarmonicMeasureDimensionGap`)

- **Paper:** `arXiv:2612.11001` (`math.CA`)
- **Title:** A dimension-independent gap for harmonic measure
- **Authors:** Matthew J. Colbrook, Siavash Sadeghi
- **Sweep / Cycle:** `SW=19927` / `Cycle #1920` / `OPP-2026-12-08-19957`

## Summary of Exact-Q & Constructive Lean Content
We formalize the dimension-gap arithmetic of Colbrook and Sadeghi for harmonic measure in $\mathbb{R}^d$ ($d \ge 3$): the uniform gap $D_d \le d - \frac{2}{3}$, the improved 3D bounds $D_3 < \frac{102}{49} < \frac{25}{11} < \frac{7}{3}$, exact verification of the parabolic entropy parametrization $A = (1 + u/m)^m$, $C = \frac{m+1}{m}(A - 1)$, $\theta = (1 - u) A$, and gap $\frac{C + \theta}{1 + C + \theta/2}$ (recovering $\frac{25}{11}$ at $m = 2, u = \frac{1}{2}$), and exact ordering/quadratic discriminant properties of $(1 + a + 2a/m) t_m^2 + t_m - a = 0$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_harmonic_measure_dimension_gap.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/HarmonicMeasureDimensionGap.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
