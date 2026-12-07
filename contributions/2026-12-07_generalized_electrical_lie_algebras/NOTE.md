# Cycle #1377 — Generalized Electrical Lie Algebras and Model Wonderful Varieties

- **Source:** [arXiv:2612.07548](https://arxiv.org/abs/2612.07548) (`math.RT` / `math.AG` / `math.RA`)
- **Author:** Zhenyu Zhou
- **Scope:** Exact rational (`fractions.Fraction`) matrix Lie-algebra verification across $\mathfrak{sl}_3$ ($A_2$), $\mathfrak{sl}_4$ ($A_3$), and $\mathfrak{sp}_4$ ($C_2$): Chevalley relations, Proposition `prop:vertex` ($\exp(-a_i\operatorname{ad}f_i)e_i$ and generalized Serre relations `eq:relations` with $b_{ij} = a_{ji}a_ia_j$), and Theorem `thm:2.5` bipartite edge-weighted generators `X_w(d)` verified identically by commutator brackets, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` matrices): [`verify_generalized_electrical_lie_algebras.py`](verify_generalized_electrical_lie_algebras.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`GeneralizedElectricalLieAlgebras.lean`](lean/GeneralizedElectricalLieAlgebras.lean)
