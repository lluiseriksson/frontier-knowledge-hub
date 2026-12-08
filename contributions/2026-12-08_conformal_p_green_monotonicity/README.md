# Monotonicity Formulas for Conformal $p$-Green Functions (`arXiv:2612.11390`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of sharp Ricci-positive spherical gradient comparisons $|\nabla s|^2 + \frac{k s^2}{4} \le 1$, monotonicity threshold $\beta \ge \frac{n-p}{n-1}$, and trigonometric envelope bounds (arXiv:2612.11390):

- Exact $\mathbb{Q}$ verification of quadratic gradient ellipses $g^2 + \frac{k s^2}{4} \le 1$, derivative scaling $2 + \frac{2}{a}$, and critical monotonicity exponent $\beta \ge \frac{n-p}{n-1}$.

## Files
- `verify_conformal_p_green_monotonicity.py` — pure-stdlib zero-float conformal $p$-Green comparison verifier.
- `lean/ConformalPGreenMonotonicity.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
