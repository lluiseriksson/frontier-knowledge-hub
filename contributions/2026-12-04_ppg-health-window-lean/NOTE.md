# A Smartphone Photoplethysmography Foundation Model for Multidimensional Health Assessment: Constructive Lean 4 Universal PPG segmentation identity proving slicing any `N`-sample pulse waveform into windows of length `W` exactly conserves all samples (`W * (N / W) + N % W = N`)

- **Original Paper:** Matt Whitehill, Ryan Young, Michael Fagundo, Sarah Melby, Eric Chen, Yash Mishra, [arXiv:2612.01357](https://arxiv.org/abs/2612.01357)
- **Date (UTC):** 2026-12-04T09:45:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aefaf5561857f103`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ppg_health_window.py`](src/verify_ppg_health_window.py), [`lean/PpgHealthWindow.lean`](lean/PpgHealthWindow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matt Whitehill, Ryan Young, Michael Fagundo, Sarah Melby, Eric Chen, Yash Mishra ([arXiv:2612.01357](https://arxiv.org/abs/2612.01357), *A Smartphone Photoplethysmography Foundation Model for Multidimensional Health Assessment*) study A Smartphone Photoplethysmography Foundation Model for Multidimensional Health Assessment.

## Our Verified Contribution

1. **Universal PPG segmentation identity proving slicing any `N`-sample pulse waveform into windows of length `W` exactly conserves all samples (`W * (N / W) + N % W = N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Smartphone-PPG Foundation-Model Windowed-Waveform Partition Identity) (Python `0/0/0`, `aefaf5561857f103`):** exact-Q/integer verification.
