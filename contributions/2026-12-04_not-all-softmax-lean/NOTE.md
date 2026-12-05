# Not Every Token Deserves Softmax: Constructive Lean 4 Universal Selective-Softmax Savings proving reserving costly softmax (`cSoft > cLin`) for `kSoft < N` salient tokens strictly reduces total cost `kSoft * cSoft + (N - kSoft) * cLin < N * cSoft` by exact `(N - kSoft) * (cSoft - cLin)`

- **Original Paper:** Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu, [arXiv:2612.06276](https://arxiv.org/abs/2612.06276)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aaa86ba35418f8c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_not_all_softmax.py`](src/verify_not_all_softmax.py), [`lean/NotAllSoftmax.lean`](lean/NotAllSoftmax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu ([arXiv:2612.06276](https://arxiv.org/abs/2612.06276), *Not Every Token Deserves Softmax*) study Not Every Token Deserves Softmax.

## Our Verified Contribution

1. **Universal Selective-Softmax Savings proving reserving costly softmax (`cSoft > cLin`) for `kSoft < N` salient tokens strictly reduces total cost `kSoft * cSoft + (N - kSoft) * cLin < N * cSoft` by exact `(N - kSoft) * (cSoft - cLin)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Selective-Softmax Hybrid Token-Routing Compute-Savings Identity) (Python `0/0/0`, `aaa86ba35418f8c1`):** exact-Q/integer verification.
