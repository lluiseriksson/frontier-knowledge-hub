# Iterative Rounding for Determinant Maximization and Real Stable Polynomials (`arXiv:2612.11506`)

Pure-stdlib exact rational Cauchy–Binet verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of regularized determinant maximization (arXiv:2612.11506):

- Exact Cauchy–Binet multilinear expansion $\det(\sum x_i v_i v_i^\top) = \sum_{|S|=d} \det(V_S)^2 \prod_{i\in S} x_i$ over $\mathbb{Q}$.
- Regularizer Hessian bounds $0 \le H_-(x) \le d$, $2 H_+(x) - 9 H_-(x) \le m/6$, and $g(x) \le 14 d$ with phase threshold $m \ge 12 d$.

## Files
- `verify_iterative_rounding_determinant_real_stable.py` — pure-stdlib zero-float determinant & regularizer verifier.
- `lean/IterativeRoundingDeterminantRealStable.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
