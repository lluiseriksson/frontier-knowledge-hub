# A Shallow Recurrent Decoder for Dynamic State Estimation with a Limited Number of PMUs in Power Systems: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Andrea Pomarico, Alberto Berizzi, J. Nathan Kutz, [arXiv:2607.00116](https://arxiv.org/abs/2607.00116)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`584719023fbbdc0e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shallow_recurrent_decoder_00116.py`](src/verify_shallow_recurrent_decoder_00116.py), [`lean/ShallowRecurrentDecoder00116.lean`](lean/ShallowRecurrentDecoder00116.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Pomarico, Alberto Berizzi, J. Nathan Kutz ([arXiv:2607.00116](https://arxiv.org/abs/2607.00116), *A Shallow Recurrent Decoder for Dynamic State Estimation with a Limited Number of PMUs in Power Systems*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `584719023fbbdc0e`):** exact rational/integer verification.
