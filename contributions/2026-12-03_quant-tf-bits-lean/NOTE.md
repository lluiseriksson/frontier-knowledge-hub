# Preserving Regularity in Finite-Precision Transformer Approximation: Constructive Lean 4 Universal finite-precision quantization-grid theorem (`L(b) = 2 ^ b`)

- **Original Paper:** Yuling Jiao, Huazhen Lin, Yuchen Luo, Wei Shao, Jerry Zhijian Yang, [arXiv:2612.04218](https://arxiv.org/abs/2612.04218)
- **Date (UTC):** 2026-12-03T22:41:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`192c6d00277707ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quant_tf_bits.py`](src/verify_quant_tf_bits.py), [`lean/QuantTfBits.lean`](lean/QuantTfBits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuling Jiao, Huazhen Lin, Yuchen Luo, Wei Shao, Jerry Zhijian Yang ([arXiv:2612.04218](https://arxiv.org/abs/2612.04218), *Preserving Regularity in Finite-Precision Transformer Approximation*) study Preserving Regularity in Finite-Precision Transformer Approximation.

## Our Verified Contribution

1. **Universal finite-precision quantization-grid theorem (`L(b) = 2 ^ b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite-Precision Transformer Approximation: Bit-Width Level-Doubling Law) (Python `0/0/0`, `192c6d00277707ad`):** exact-Q/integer verification.
