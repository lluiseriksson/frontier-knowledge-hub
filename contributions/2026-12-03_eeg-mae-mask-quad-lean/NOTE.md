# An Empirical Comparison of Pretraining Objectives for EEG Foundation Models: Constructive Lean 4 Universal MAE quadratic-attention savings identity proving masking `m <= l` EEG tokens saves exact `m * (2*l - m)` pairwise encoder interactions (`(l - m)^2 + m*(2*l - m) = l^2`)

- **Original Paper:** Jiansheng Niu, Maurice Abou Jaoude, Aravind Ravi, Taha Morshedzadeh, Nicolas Florez Torres, David Marcel Baum, [arXiv:2612.04233](https://arxiv.org/abs/2612.04233)
- **Date (UTC):** 2026-12-04T02:34:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b26d51ee86db56e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eeg_mae_mask_quad.py`](src/verify_eeg_mae_mask_quad.py), [`lean/EegMaeMaskQuad.lean`](lean/EegMaeMaskQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiansheng Niu, Maurice Abou Jaoude, Aravind Ravi, Taha Morshedzadeh, Nicolas Florez Torres, David Marcel Baum ([arXiv:2612.04233](https://arxiv.org/abs/2612.04233), *An Empirical Comparison of Pretraining Objectives for EEG Foundation Models*) study An Empirical Comparison of Pretraining Objectives for EEG Foundation Models.

## Our Verified Contribution

1. **Universal MAE quadratic-attention savings identity proving masking `m <= l` EEG tokens saves exact `m * (2*l - m)` pairwise encoder interactions (`(l - m)^2 + m*(2*l - m) = l^2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EEG Foundation Model Masked Autoencoding Quadratic Encoder Savings) (Python `0/0/0`, `b26d51ee86db56e3`):** exact-Q/integer verification.
