# Iterated Treewidth: Constructive Lean 4 Universal Treewidth Monotonicity & Iteration Gap proving `w1 <= w2` preserves bag-size bound `w1 + 1 <= w2 + 1` and any positive iteration depth `1 <= k` strictly enlarges width `w1 < w1 + k` by exact increment `k`

- **Original Paper:** Freddie Illingworth, Nikolai Karol, Chun-Hung Liu, Piotr Micek, Bojan Mohar, Sergey Norin, Raphael Steiner, David R. Wood, [arXiv:2612.04784](https://arxiv.org/abs/2612.04784)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1462faf41fa0e5a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iterated_treewidth.py`](src/verify_iterated_treewidth.py), [`lean/IteratedTreewidth.lean`](lean/IteratedTreewidth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Freddie Illingworth, Nikolai Karol, Chun-Hung Liu, Piotr Micek, Bojan Mohar, Sergey Norin, Raphael Steiner, David R. Wood ([arXiv:2612.04784](https://arxiv.org/abs/2612.04784), *Iterated Treewidth*) study Iterated Treewidth.

## Our Verified Contribution

1. **Universal Treewidth Monotonicity & Iteration Gap proving `w1 <= w2` preserves bag-size bound `w1 + 1 <= w2 + 1` and any positive iteration depth `1 <= k` strictly enlarges width `w1 < w1 + k` by exact increment `k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Iterated Treewidth Bag-Size & Depth Monotonicity Bound) (Python `0/0/0`, `1462faf41fa0e5a9`):** exact-Q/integer verification.
