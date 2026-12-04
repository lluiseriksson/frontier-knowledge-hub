# The DESI Transients Survey. II: Convolutional Neural Networks and Transformers for the Automated Classification of Transients (CoNNTACT): Constructive Lean 4 Universal classification count-conservation bounds proving true-positive count never exceeds predicted positives (`tp <= tp + fp`) or actual positives (`tp <= tp + fn`), and total events partition cleanly (`(tp + fp) + (fn + tn) = tp + fp + fn + tn`)

- **Original Paper:** Emma E. Yu, Xander J. Hall, Antonella Palmese, Ariel Amsellem, Segev BenZvi, Jessica Nicole Aguilar, [arXiv:2612.01044](https://arxiv.org/abs/2612.01044)
- **Date (UTC):** 2026-12-04T07:17:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34c1b58f2c1b5619`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_desi_conntact_cls.py`](src/verify_desi_conntact_cls.py), [`lean/DesiConntactCls.lean`](lean/DesiConntactCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emma E. Yu, Xander J. Hall, Antonella Palmese, Ariel Amsellem, Segev BenZvi, Jessica Nicole Aguilar ([arXiv:2612.01044](https://arxiv.org/abs/2612.01044), *The DESI Transients Survey. II: Convolutional Neural Networks and Transformers for the Automated Classification of Transients (CoNNTACT)*) study The DESI Transients Survey. II: Convolutional Neural Networks and Transformers for the Automated Classification of Transients (CoNNTACT).

## Our Verified Contribution

1. **Universal classification count-conservation bounds proving true-positive count never exceeds predicted positives (`tp <= tp + fp`) or actual positives (`tp <= tp + fn`), and total events partition cleanly (`(tp + fp) + (fn + tn) = tp + fp + fn + tn`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DESI CoNNTACT Transient-Classification Confusion-Matrix Bounds) (Python `0/0/0`, `34c1b58f2c1b5619`):** exact-Q/integer verification.
