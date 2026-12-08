# Actively Learned Residual Manifold Surrogates of Coupled Multidisciplinary Systems

- **arXiv ID:** `2612.11162` (`math.OC`)
- **Authors:** Kail Yuan, Ashwin Renganathan
- **Paper:** *Actively Learned Residual Manifold Surrogates of Coupled Multidisciplinary Systems*
- **Corpus Coordinates:** Batch 253 (`#1972`), `SW=19979`, `CN=18483`

## Summary of Verified Results

1. **Multidisciplinary Equilibrium Residuals & Banach Contraction FPI Bounds (`eqn:md_system`–`eq:residual-condition`):**
   Pure-`Fraction` verification on coupled Gauss–Seidel and Jacobi fixed-point maps $y_i = f_i(\mathbf{x}, \mathbf{y}_{-i})$ proves exact contraction error decay $\|\mathbf{y}^{(k)} - \mathbf{y}^\star\|_1 \le \frac{L^k}{1-L}\|\mathbf{y}^{(1)} - \mathbf{y}^{(0)}\|_1$ for spectral contraction factor $L < 1$, zero-residual characterization $r_i(\mathbf{x}, \mathbf{y}) = y_i - f_i(\mathbf{x}, \mathbf{y}_{-i}) = 0 \iff \mathbf{y} = \mathbf{y}^\star$, and Schur-regular $(I - J_f)$ implicit equilibrium sensitivity solves.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ResidualManifoldMultidisciplinary.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for coupling residuals, fixed-point zero equivalence, triangle metric contraction bounds, manifold tangent orthogonality, and discipline count budgets.

## Verification

- Python (`python -W error verify_residual_manifold_multidisciplinary.py`): zero-float exact rational fixed-point contraction & residual verification.
- Lean 4.36.0 (`lean/ResidualManifoldMultidisciplinary.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
