# Adaptive Quantization in Generative Flow Networks for Probabilistic Sequential Prediction: Constructive Lean 4 Universal bin-refinement monotonicity proving doubling `B >= 1` quantization bins to `2 * B` strictly increases discrete predictive resolution (`B < 2 * B`) while halving max integer bin width

- **Original Paper:** Nadhir Hassen, Zhen Zhang, Johan Verjans, [arXiv:2612.03658](https://arxiv.org/abs/2612.03658)
- **Date (UTC):** 2026-12-04T04:50:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d551b0b1d9bb6371`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gflow_adapt_quant.py`](src/verify_gflow_adapt_quant.py), [`lean/GflowAdaptQuant.lean`](lean/GflowAdaptQuant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nadhir Hassen, Zhen Zhang, Johan Verjans ([arXiv:2612.03658](https://arxiv.org/abs/2612.03658), *Adaptive Quantization in Generative Flow Networks for Probabilistic Sequential Prediction*) study Adaptive Quantization in Generative Flow Networks for Probabilistic Sequential Prediction.

## Our Verified Contribution

1. **Universal bin-refinement monotonicity proving doubling `B >= 1` quantization bins to `2 * B` strictly increases discrete predictive resolution (`B < 2 * B`) while halving max integer bin width (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generative Flow Network Adaptive Quantization Bin-Refinement Monotonicity) (Python `0/0/0`, `d551b0b1d9bb6371`):** exact-Q/integer verification.
