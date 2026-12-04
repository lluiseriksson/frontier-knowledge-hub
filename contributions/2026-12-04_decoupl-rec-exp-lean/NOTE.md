# The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification: Constructive Lean 4 Universal Decoupled-Budget Conservation proving reallocating `1 <= d <= bRec` samples from recommendation to exploration strictly raises exploration coverage `bExp < bExp + d` while conserving total sample budget `(bExp + d) + (bRec - d) = bExp + bRec`

- **Original Paper:** Kaixiang Wang, Zhaojiacheng Zhou, Junjie Li, Jiong Lou, Jie Li, [arXiv:2612.05912](https://arxiv.org/abs/2612.05912)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5b425b5615661c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decoupl_rec_exp.py`](src/verify_decoupl_rec_exp.py), [`lean/DecouplRecExp.lean`](lean/DecouplRecExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaixiang Wang, Zhaojiacheng Zhou, Junjie Li, Jiong Lou, Jie Li ([arXiv:2612.05912](https://arxiv.org/abs/2612.05912), *The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification*) study The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification.

## Our Verified Contribution

1. **Universal Decoupled-Budget Conservation proving reallocating `1 <= d <= bRec` samples from recommendation to exploration strictly raises exploration coverage `bExp < bExp + d` while conserving total sample budget `(bExp + d) + (bRec - d) = bExp + bRec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Decoupled Exploration-Recommendation Hybrid Policy Budget Tradeoff) (Python `0/0/0`, `d5b425b5615661c4`):** exact-Q/integer verification.
