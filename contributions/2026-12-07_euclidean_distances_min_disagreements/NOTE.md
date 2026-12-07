# Cycle #1381 — Fitting Euclidean Distances with Minimum Disagreements

- **Source:** [arXiv:2612.07493](https://arxiv.org/abs/2612.07493) (`cs.CG` / `cs.DS`)
- **Authors:** Sujoy Bhore, Devdan Dey, Arnaud de Mesmay, Alantha Newman
- **Scope:** Exact rational (`fractions.Fraction`) verification across $\mathbb{Q}^2, \mathbb{Q}^3, \mathbb{Q}^4$ of Lemma `lem:reflection` (orthogonal bisector reflection preserving $A_W$ pointwise and all Euclidean distances), integer triangle-obstruction EMVD disagreement witness, and Lemma `l:controlled` edge-drop budgets, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_euclidean_distances_min_disagreements.py`](verify_euclidean_distances_min_disagreements.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EuclideanDistancesMinDisagreements.lean`](lean/EuclideanDistancesMinDisagreements.lean)
