# Pruning Redundant Literals in Tsetlin Machines via Minimal Co-Firing Clauses: Constructive Lean 4 Universal Tsetlin-clause compression proving pruning redundant literals per clause (`lPruned < lFull`) across `1 <= C` co-firing clauses strictly reduces total evaluated literals (`C * lPruned < C * lFull`)

- **Original Paper:** Kunal Dumbre, Mayur Shende, Ole-Christoffer Granmo, Lei Jiao, [arXiv:2612.01468](https://arxiv.org/abs/2612.01468)
- **Date (UTC):** 2026-12-04T09:45:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0433cbdcb7f56882`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tsetlin_lit_prune.py`](src/verify_tsetlin_lit_prune.py), [`lean/TsetlinLitPrune.lean`](lean/TsetlinLitPrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kunal Dumbre, Mayur Shende, Ole-Christoffer Granmo, Lei Jiao ([arXiv:2612.01468](https://arxiv.org/abs/2612.01468), *Pruning Redundant Literals in Tsetlin Machines via Minimal Co-Firing Clauses*) study Pruning Redundant Literals in Tsetlin Machines via Minimal Co-Firing Clauses.

## Our Verified Contribution

1. **Universal Tsetlin-clause compression proving pruning redundant literals per clause (`lPruned < lFull`) across `1 <= C` co-firing clauses strictly reduces total evaluated literals (`C * lPruned < C * lFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tsetlin-Machine Redundant-Literal Pruning Dominance) (Python `0/0/0`, `0433cbdcb7f56882`):** exact-Q/integer verification.
