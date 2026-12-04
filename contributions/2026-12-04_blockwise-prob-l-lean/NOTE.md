# A Blockwise Probability Loss Function for Multiclass Classification Learning: Constructive Lean 4 Universal Blockwise-Coarsening Simplex Conservation proving grouping four class probabilities `p1 + p2 + p3 + p4 = D` into two disjoint blocks `b1 = p1 + p2` and `b2 = p3 + p4` strictly conserves total mass `b1 + b2 = D` and satisfies `p1 <= b1 ∧ b1 <= D`

- **Original Paper:** Giovani Chrestani, Johan Thunberg, Michael Lentmaier, [arXiv:2612.05403](https://arxiv.org/abs/2612.05403)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`058eadc637001818`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blockwise_prob_l.py`](src/verify_blockwise_prob_l.py), [`lean/BlockwiseProbL.lean`](lean/BlockwiseProbL.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giovani Chrestani, Johan Thunberg, Michael Lentmaier ([arXiv:2612.05403](https://arxiv.org/abs/2612.05403), *A Blockwise Probability Loss Function for Multiclass Classification Learning*) study A Blockwise Probability Loss Function for Multiclass Classification Learning.

## Our Verified Contribution

1. **Universal Blockwise-Coarsening Simplex Conservation proving grouping four class probabilities `p1 + p2 + p3 + p4 = D` into two disjoint blocks `b1 = p1 + p2` and `b2 = p3 + p4` strictly conserves total mass `b1 + b2 = D` and satisfies `p1 <= b1 ∧ b1 <= D` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Blockwise Multiclass Probability Loss Partition-Coarsening Conservation) (Python `0/0/0`, `058eadc637001818`):** exact-Q/integer verification.
