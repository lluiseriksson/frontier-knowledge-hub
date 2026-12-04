# Convolutional Neural Network-Driven Item Response Theory: Mechanisms for Accuracy Improvement in Computerized Adaptive Testing: Constructive Lean 4 Universal IRT Rasch-logit ordering proving that for examinee ability `theta` and item difficulties `b1 <= b2`, the harder item has lower success logit `theta - b2 <= theta - b1` with exact gap `b2 - b1`

- **Original Paper:** Wentao Zhou, Yan Deng, [arXiv:2612.02461](https://arxiv.org/abs/2612.02461)
- **Date (UTC):** 2026-12-04T04:50:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50fcdc3b127912fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cnn_irt_cat_ability.py`](src/verify_cnn_irt_cat_ability.py), [`lean/CnnIrtCatAbility.lean`](lean/CnnIrtCatAbility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wentao Zhou, Yan Deng ([arXiv:2612.02461](https://arxiv.org/abs/2612.02461), *Convolutional Neural Network-Driven Item Response Theory: Mechanisms for Accuracy Improvement in Computerized Adaptive Testing*) study Convolutional Neural Network-Driven Item Response Theory: Mechanisms for Accuracy Improvement in Computerized Adaptive Testing.

## Our Verified Contribution

1. **Universal IRT Rasch-logit ordering proving that for examinee ability `theta` and item difficulties `b1 <= b2`, the harder item has lower success logit `theta - b2 <= theta - b1` with exact gap `b2 - b1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CNN-Driven Item Response Theory Difficulty-Logit Antitonicity Bound) (Python `0/0/0`, `50fcdc3b127912fb`):** exact-Q/integer verification.
