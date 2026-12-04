# HERON: Electrocardiogram Reconstruction from Photoplethysmography with Multimodal Conditioning: Constructive Lean 4 Universal Multimodal Conditioning Error Reduction proving positive conditioning gain `gain >= 1` with `eMulti + gain = eUni` yields `eMulti < eUni`

- **Original Paper:** Shuitsu Koyama, Shuntaro Suzuki, Shunya Nagashima, [arXiv:2612.00225](https://arxiv.org/abs/2612.00225)
- **Date (UTC):** 2026-12-04T12:06:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`475e1a70b5193d4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_heron_ppg_ecg.py`](src/verify_heron_ppg_ecg.py), [`lean/HeronPpgEcg.lean`](lean/HeronPpgEcg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuitsu Koyama, Shuntaro Suzuki, Shunya Nagashima ([arXiv:2612.00225](https://arxiv.org/abs/2612.00225), *HERON: Electrocardiogram Reconstruction from Photoplethysmography with Multimodal Conditioning*) study HERON: Electrocardiogram Reconstruction from Photoplethysmography with Multimodal Conditioning.

## Our Verified Contribution

1. **Universal Multimodal Conditioning Error Reduction proving positive conditioning gain `gain >= 1` with `eMulti + gain = eUni` yields `eMulti < eUni` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HERON Multimodal PPG-to-ECG Reconstruction Error Reduction) (Python `0/0/0`, `475e1a70b5193d4b`):** exact-Q/integer verification.
