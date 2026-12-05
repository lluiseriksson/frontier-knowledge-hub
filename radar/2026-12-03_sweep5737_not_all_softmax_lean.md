# Sweep #5737 — Not Every Token Deserves Softmax: Constructive Lean 4 Universal Selective-Softmax Savings proving reserving costly softmax (`cSoft > cLin`) for `kSoft < N` salient tokens strictly reduces total cost `kSoft * cSoft + (N - kSoft) * cLin < N * cSoft` by exact `(N - kSoft) * (cSoft - cLin)` (`arXiv:2612.06276`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu ([arXiv:2612.06276](https://arxiv.org/abs/2612.06276))
- **Contribution:** `contributions/2026-12-04_not-all-softmax-lean` (#5561)
- **Verification:** Python `0/0/0` (`aaa86ba35418f8c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Selective-Softmax Savings proving reserving costly softmax (`cSoft > cLin`) for `kSoft < N` salient tokens strictly reduces total cost `kSoft * cSoft + (N - kSoft) * cLin < N * cSoft` by exact `(N - kSoft) * (cSoft - cLin)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Selective-Softmax Hybrid Token-Routing Compute-Savings Identity) (`0/0/0`):** exact arithmetic audit (`aaa86ba35418f8c1`).
