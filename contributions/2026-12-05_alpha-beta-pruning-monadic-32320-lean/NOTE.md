# Alpha-Beta Pruning via Monadic Continuations: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Martín Escardó, Paulo Oliva, [arXiv:2611.32320](https://arxiv.org/abs/2611.32320)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65ebc29fb4318c74`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alpha_beta_pruning_monadic_32320.py`](src/verify_alpha_beta_pruning_monadic_32320.py), [`lean/AlphaBetaPruningMonadic32320.lean`](lean/AlphaBetaPruningMonadic32320.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martín Escardó, Paulo Oliva ([arXiv:2611.32320](https://arxiv.org/abs/2611.32320), *Alpha-Beta Pruning via Monadic Continuations*) present results in cs.AI.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `65ebc29fb4318c74`):** exact rational/integer verification.
