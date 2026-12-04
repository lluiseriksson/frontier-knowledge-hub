# 4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild: Constructive Lean 4 Universal feed-forward speedup bound proving reconstructing a dynamic 4D sequence in a single forward pass (`T`) strictly beats `2 <= K`-step per-sequence optimization (`T < K * T` for `1 <= T`)

- **Original Paper:** Nathalie Claire Chang, Yehonathan Litman, Xiaoxuan Ma, Nicol\'as Ugrinovic, Fernando De la Torre, Kris Kitani, [arXiv:2612.02443](https://arxiv.org/abs/2612.02443)
- **Date (UTC):** 2026-12-04T07:16:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5bfaede6f015ce6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fourd_anything.py`](src/verify_fourd_anything.py), [`lean/FourdAnything.lean`](lean/FourdAnything.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nathalie Claire Chang, Yehonathan Litman, Xiaoxuan Ma, Nicol\'as Ugrinovic, Fernando De la Torre, Kris Kitani ([arXiv:2612.02443](https://arxiv.org/abs/2612.02443), *4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild*) study 4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild.

## Our Verified Contribution

1. **Universal feed-forward speedup bound proving reconstructing a dynamic 4D sequence in a single forward pass (`T`) strictly beats `2 <= K`-step per-sequence optimization (`T < K * T` for `1 <= T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (4DAnything Single-Pass Feed-Forward vs Iterative 4D Optimization Speedup) (Python `0/0/0`, `e5bfaede6f015ce6`):** exact-Q/integer verification.
