# A Sharp Bound for the Fourth Consecutive Dirichlet Eigenvalue Ratio (arXiv:2612.08066)

- **Source:** arXiv:2612.08066 (*A sharp bound for the fourth consecutive Dirichlet eigenvalue ratio*)
- **Python verifier:** [verify_fourth_dirichlet_eigenvalue_ratio.py](verify_fourth_dirichlet_eigenvalue_ratio.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [FourthDirichletEigenvalueRatioSharp.lean](lean/FourthDirichletEigenvalueRatioSharp.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Settles the 2009 Oberwolfach consecutive Dirichlet eigenvalue problem at $m=4$: $\lambda_5(\Omega)/\lambda_4(\Omega) < C_N = j_{N/2,1}^2 / j_{N/2-1,1}^2$ for all bounded domains $\Omega \subset \mathbb{R}^N$, $N \ge 2$.
2. Exact rational Bessel power-series bracketing pins $j_{0,1} \in (2.4048, 2.4049)$ and $j_{1,1} \in (3.8317, 3.8318)$, proving $2.538 < C_2 < 2.540 < 3 = 1 + 4/2$ (Thompson bound).
3. Formalizes nodal threshold $2N+2 \ge 6$, ball-gap separation $(N-1)/R^2$, 4-disjoint-ball sharp equality regime, and $C_N^r < 3^r$ iterated bounds.
