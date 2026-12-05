# Exact theory of next-token prediction: Constructive Lean 4 Universal Softmax Probability Conservation proving next-token probability mass `tot = pTop + pTail` with nonzero off-top tail mass `1 <= pTail` satisfies `pTop < tot` and `tot - pTop = pTail`.

- **Original Paper:** Mengyao An, Haiping Huang, [arXiv:2611.40496](https://arxiv.org/abs/2611.40496)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5ff8fc094fbfbc61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_next_tok_exact.py`](src/verify_next_tok_exact.py), [`lean/NextTokExact.lean`](lean/NextTokExact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengyao An, Haiping Huang ([arXiv:2611.40496](https://arxiv.org/abs/2611.40496), *Exact theory of next-token prediction*) study Exact theory of next-token prediction.

## Our Verified Contribution

1. **Universal Softmax Probability Conservation proving next-token probability mass `tot = pTop + pTail` with nonzero off-top tail mass `1 <= pTail` satisfies `pTop < tot` and `tot - pTop = pTail`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exact Next-Token-Prediction Softmax Simplex Top-vs-Tail Mass Conservation) (Python `0/0/0`, `5ff8fc094fbfbc61`):** exact-Q/integer verification.
