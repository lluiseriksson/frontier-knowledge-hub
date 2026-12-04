# QWER: Quantized Weights and Errors in Reasoning at Three Bits: Constructive Lean 4 Universal 3-bit memory dominance proving storing `1 <= P` reasoning-model parameters at 3-bit precision strictly beats any 4-bit or higher precision `4 <= b` (`P * 3 < P * b`)

- **Original Paper:** Minseok Shin, [arXiv:2612.01177](https://arxiv.org/abs/2612.01177)
- **Date (UTC):** 2026-12-04T09:45:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd7c289a228bd561`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qwer_3bit_quant.py`](src/verify_qwer_3bit_quant.py), [`lean/Qwer3bitQuant.lean`](lean/Qwer3bitQuant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minseok Shin ([arXiv:2612.01177](https://arxiv.org/abs/2612.01177), *QWER: Quantized Weights and Errors in Reasoning at Three Bits*) study QWER: Quantized Weights and Errors in Reasoning at Three Bits.

## Our Verified Contribution

1. **Universal 3-bit memory dominance proving storing `1 <= P` reasoning-model parameters at 3-bit precision strictly beats any 4-bit or higher precision `4 <= b` (`P * 3 < P * b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QWER 3-Bit Reasoning-Weight Quantization Footprint Dominance) (Python `0/0/0`, `cd7c289a228bd561`):** exact-Q/integer verification.
