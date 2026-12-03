# A rank-cut bound for the four-state rendezvous time: Constructive Lean 4 Universal Strict Coefficient Improvement (81/242 < 459/1000) & Exact Cleared-Denominator Bound

- **Original Paper:** Xinping Su, [arXiv:2612.02493](https://arxiv.org/abs/2612.02493)
- **Date (UTC):** 2026-12-03T17:02:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7441192980e7988d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rendezvous_t4_rank_cut.py`](src/verify_rendezvous_t4_rank_cut.py), [`lean/RendezvousT4RankCut.lean`](lean/RendezvousT4RankCut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinping Su ([arXiv:2612.02493](https://arxiv.org/abs/2612.02493), *A rank-cut bound for the four-state rendezvous time*) prove T_4 <= (81/242) n^2 + 3n + 1 for synchronizing automata on n >= 4 states, lowering the leading quadratic constant below 0.335.

## Our Verified Contribution

1. **Universal Strict Coefficient Improvement (81/242 < 459/1000) & Exact Cleared-Denominator Bound (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Quadratic Coefficient Comparison Audit (Python `0/0/0`, `7441192980e7988d`):** exact-Q/integer verification.
