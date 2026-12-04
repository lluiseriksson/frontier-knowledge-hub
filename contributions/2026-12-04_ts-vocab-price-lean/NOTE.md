# The Price of a Vocabulary: Finite-Sample Laws for Time-Series Tokenization: Constructive Lean 4 Universal Finite-Sample Vocabulary Coverage Bound proving that when training corpus has `N` token occurrences and vocabulary size `V` satisfies `N < V`, at least `V - N >= 1` vocabulary tokens remain completely unseen during training

- **Original Paper:** Lining Hu, Ting Liu, Yuzhuo Fu, [arXiv:2612.05476](https://arxiv.org/abs/2612.05476)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`943b31167e085e77`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ts_vocab_price.py`](src/verify_ts_vocab_price.py), [`lean/TsVocabPrice.lean`](lean/TsVocabPrice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lining Hu, Ting Liu, Yuzhuo Fu ([arXiv:2612.05476](https://arxiv.org/abs/2612.05476), *The Price of a Vocabulary: Finite-Sample Laws for Time-Series Tokenization*) study The Price of a Vocabulary: Finite-Sample Laws for Time-Series Tokenization.

## Our Verified Contribution

1. **Universal Finite-Sample Vocabulary Coverage Bound proving that when training corpus has `N` token occurrences and vocabulary size `V` satisfies `N < V`, at least `V - N >= 1` vocabulary tokens remain completely unseen during training (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Series Tokenization Finite-Sample Vocabulary-Coverage Pigeonhole Bound) (Python `0/0/0`, `943b31167e085e77`):** exact-Q/integer verification.
