# Thoughtful Prediction for Data-Efficient Pretraining: Constructive Lean 4 Universal Pretraining Data-Efficiency Bound proving saving `nSave >= 1` unique pretraining tokens (`nEff + nSave = nStd`) to reach target loss strictly reduces required corpus size `nEff < nStd ∧ nStd - nEff = nSave`

- **Original Paper:** Jack Hsieh, Neil Band, Tengyu Ma, Tatsunori Hashimoto, [arXiv:2612.05253](https://arxiv.org/abs/2612.05253)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`389ffd2baf7a16fa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_thought_pretrain.py`](src/verify_thought_pretrain.py), [`lean/ThoughtPretrain.lean`](lean/ThoughtPretrain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jack Hsieh, Neil Band, Tengyu Ma, Tatsunori Hashimoto ([arXiv:2612.05253](https://arxiv.org/abs/2612.05253), *Thoughtful Prediction for Data-Efficient Pretraining*) study Thoughtful Prediction for Data-Efficient Pretraining.

## Our Verified Contribution

1. **Universal Pretraining Data-Efficiency Bound proving saving `nSave >= 1` unique pretraining tokens (`nEff + nSave = nStd`) to reach target loss strictly reduces required corpus size `nEff < nStd ∧ nStd - nEff = nSave` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thoughtful Prediction Data-Efficient Pretraining Sample-Reduction Bound) (Python `0/0/0`, `389ffd2baf7a16fa`):** exact-Q/integer verification.
