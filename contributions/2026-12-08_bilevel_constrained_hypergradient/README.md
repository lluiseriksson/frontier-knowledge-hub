# Gradient Descent Algorithm for Lower-Level Constrained Bilevel Optimisation

- **arXiv ID:** `2612.11217` (`math.OC`)
- **Authors:** Samuel J. Ward, Alain B. Zemkoho, Selin D. Ahipaşaoğlu
- **Paper:** *Gradient descent algorithm for lower-level constrained bilevel optimisation*
- **Corpus Coordinates:** Batch 254 Milestone (`#1978`), `SW=19985`, `CN=18489`

## Summary of Verified Results

1. **Exact Constrained Bilevel Hypergradients, Dempe–Dutta KKT Pieces & Matrix-Inverse Stability (`eq:B_A`, `eq:dd_problem`, `eq:difference_of_inverse_matrices`):**
   Pure-`Fraction` verification confirms exact implicit generalized hypergradients $h(x, A) = \nabla_x f - A_x^\top (A_y^{-1})^\top \nabla_y f$ on the piecewise-smooth Dempe–Dutta bilevel program (`F'(x) = 4x - 2` at $x > 0$) and quadratic KKT solution maps $y(x) = (\max(x,0), \max(x,0), \max(-x,0), \max(-x,0))$, exact NCP complementarity $\min(a,b) = 0 \iff a, b \ge 0 \land ab = 0$, submultiplicative inverse perturbation bounds $\|A^{-1} - B^{-1}\| \le \|A^{-1}\|\|A-B\|\|B^{-1}\|$, and strongly-semismooth descent steps $\frac{1}{2} - 2 M_{\mathcal F} \eta > 0$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/BilevelConstrainedHypergradient.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for NCP complementarity products, quadratic piece hypergradients, Dempe–Dutta optimality slopes, step-size stability margins, and Elastic-Net/SVM KKT bounds.

## Verification

- Python (`python -W error verify_bilevel_constrained_hypergradient.py`): zero-float exact rational KKT & matrix-perturbation verification.
- Lean 4.36.0 (`lean/BilevelConstrainedHypergradient.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
