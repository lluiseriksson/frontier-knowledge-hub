# Shots Are Not Enough: Mask Coverage and Shot Precision in Adversarial Evaluation of Stochastic Quantum Neural Networks: Constructive Lean 4 Universal QNN Adversarial-Evaluation Cost Bound proving `nShots >= 2` circuit shots per mask across `nMasks >= 2` masks require `nShots + nMasks <= nShots * nMasks` total quantum measurements

- **Original Paper:** Pablo Rivas, [arXiv:2612.04756](https://arxiv.org/abs/2612.04756)
- **Date (UTC):** 2026-12-04T18:59:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c253e83d0605988c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qnn_shot_mask.py`](src/verify_qnn_shot_mask.py), [`lean/QnnShotMask.lean`](lean/QnnShotMask.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pablo Rivas ([arXiv:2612.04756](https://arxiv.org/abs/2612.04756), *Shots Are Not Enough: Mask Coverage and Shot Precision in Adversarial Evaluation of Stochastic Quantum Neural Networks*) study Shots Are Not Enough: Mask Coverage and Shot Precision in Adversarial Evaluation of Stochastic Quantum Neural Networks.

## Our Verified Contribution

1. **Universal QNN Adversarial-Evaluation Cost Bound proving `nShots >= 2` circuit shots per mask across `nMasks >= 2` masks require `nShots + nMasks <= nShots * nMasks` total quantum measurements (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stochastic Quantum Neural Network Shot-Mask Evaluation Query Bound) (Python `0/0/0`, `c253e83d0605988c`):** exact-Q/integer verification.
