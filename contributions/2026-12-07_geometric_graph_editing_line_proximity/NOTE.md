# Cycle #1389 — Geometric Graph Editing on the Line with Prescribed Proximity Counts

- **Source:** [arXiv:2612.07972](https://arxiv.org/abs/2612.07972) (`cs.CG`)
- **Authors:** Bodhayan Roy, Vorapong Suppakitpaisarn
- **Scope:** Exact integer and `fractions.Fraction` verification of the paper's continuous-to-discrete editing framework: exact signed edit-delta decomposition `eq:score` $F_h(P \triangle S) - F_h(P) = \sum_{x \in S} w_h(x) + \sum_{\{x,y\}\subseteq S} \sigma(x)\sigma(y) E_h(x,y) \in [-M, M]$ with $M = Bn + \binom{B}{2}$ verified exhaustively against direct subset recomputation, simultaneous interval contraction bounds (`lem:contraction`: $e \le 2tk$, births $\le 2t$, degree bound $D = 64t^2 > 2(4\alpha+\beta+2\alpha\beta)$ with $\alpha=\beta=2t$), the $2^B$ exponential signature-recurrence witness ($z_i = 2 z_{i-1} + b_i$), and the universal coordinate-set bound (`lem:universe`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer/`Fraction`): [`verify_geometric_graph_editing_line_proximity.py`](verify_geometric_graph_editing_line_proximity.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`GeometricGraphEditingLineProximity.lean`](lean/GeometricGraphEditingLineProximity.lean)
