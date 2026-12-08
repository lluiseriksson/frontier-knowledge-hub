# Multiobjective Aerodynamic Design Optimization with Decoupled Evaluations

- **arXiv ID:** `2612.11151` (`math.OC`)
- **Authors:** Peter Bachman, Ashwin Renganathan
- **Paper:** *Multiobjective Aerodynamic DesignOptimization Across Operating Conditions with Decoupled Evaluations*
- **Corpus Coordinates:** Batch 253 (`#1971`), `SW=19978`, `CN=18482`

## Summary of Verified Results

1. **Exact Gaussian Process Schur-Complement Posterior Variance & Pareto Non-Domination (`main.tex`):**
   Pure-`Fraction` positive-definite linear algebra confirms $\mu_n(\mathbf{x}) = \mathbf{k}_n^\top (K_n + \tau^2 I)^{-1}\mathbf{y}_n$ and exact Schur-complement nonnegativity $\sigma_n^2(\mathbf{x}) = k(\mathbf{x}, \mathbf{x}) - \mathbf{k}_n^\top (K_n + \tau^2 I)^{-1}\mathbf{k}_n \ge 0$ (`0 <= sigma_n^2 <= k(x, x)` decreasing as observations are added), alongside strict partial-order Pareto dominance transitivity and decoupled Thompson sampling envelope feasibility.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/MultiobjectiveGpParetoDesign.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for Pareto dominance asymmetry/transitivity, GP posterior variance brackets, decoupled acquisition feasibility, and inequality constraint slacks.

## Verification

- Python (`python -W error verify_multiobjective_gp_pareto_design.py`): zero-float exact rational GP Schur-complement & Pareto verification.
- Lean 4.36.0 (`lean/MultiobjectiveGpParetoDesign.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
