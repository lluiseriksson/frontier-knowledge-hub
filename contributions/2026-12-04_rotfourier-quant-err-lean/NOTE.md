# Quantization Everywhere with Rotated Fourier Surrogate: Constructive Lean 4 Universal Rotated Fourier Quantization Error Reduction proving strictly positive rotation gain `gain >= 1` with `eRot + gain = eRaw` implies `eRot < eRaw`

- **Original Paper:** Tianyi Chen, Sihan Chen, Xiaoyi Qu, Dan Zhao, Ruomei Yan, Can Goksen, [arXiv:2612.00568](https://arxiv.org/abs/2612.00568)
- **Date (UTC):** 2026-12-04T12:05:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a85901fc16d29b79`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rotfourier_quant_err.py`](src/verify_rotfourier_quant_err.py), [`lean/RotfourierQuantErr.lean`](lean/RotfourierQuantErr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianyi Chen, Sihan Chen, Xiaoyi Qu, Dan Zhao, Ruomei Yan, Can Goksen ([arXiv:2612.00568](https://arxiv.org/abs/2612.00568), *Quantization Everywhere with Rotated Fourier Surrogate*) study Quantization Everywhere with Rotated Fourier Surrogate.

## Our Verified Contribution

1. **Universal Rotated Fourier Quantization Error Reduction proving strictly positive rotation gain `gain >= 1` with `eRot + gain = eRaw` implies `eRot < eRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rotated Fourier Surrogate Quantization-Error Reduction) (Python `0/0/0`, `a85901fc16d29b79`):** exact-Q/integer verification.
