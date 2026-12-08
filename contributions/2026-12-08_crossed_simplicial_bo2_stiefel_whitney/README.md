# Crossed Simplicial Groups and Combinatorial Stiefel-Whitney Classes (arXiv:2612.08043)

- **Source:** Philipp Polyakov, *Crossed simplicial groups and combinatorial formulas for characteristic classes* ([arXiv:2612.08043](https://arxiv.org/abs/2612.08043))
- **Python verifier:** [verify_crossed_simplicial_bo2_stiefel_whitney.py](verify_crossed_simplicial_bo2_stiefel_whitney.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [CrossedSimplicialBo2StiefelWhitney.lean](lean/CrossedSimplicialBo2StiefelWhitney.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Classifying space model $|HD| \simeq BO(2)$ with $n$-simplices $HD_{n+1} = H_{n+1}/D_{n+1}$ of cardinality $2^n n!$ (including $|H_3| = 48$, $|D_3| = 6$, $|H_3/D_3| = 8$).
2. Anti-homomorphism $\gamma(g) = g^{-1}$ turning left crossed orbits into well-defined simplicial right quotients satisfying $\gamma(\alpha_* g) = (g^* \alpha)_* \gamma(g)$.
3. Exact mod-2 Stiefel-Whitney cocycle evaluation $(w_1 \smile w_1, w_2, w_1 \smile w_1 + w_2)$ across all $8$ 2-simplices of $H_3/D_3$.
