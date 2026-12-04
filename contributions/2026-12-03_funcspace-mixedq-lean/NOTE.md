# Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization: Constructive Lean 4 Universal mixed-precision savings proving assigning low bitwidth `bl <= bh` to `ll` insensitive layers while keeping `lh` sensitive layers at `bh` saves exact `ll * (bh - bl)` weight bits per parameter block

- **Original Paper:** Ravi Dhiman, [arXiv:2612.03270](https://arxiv.org/abs/2612.03270)
- **Date (UTC):** 2026-12-04T04:51:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5adc46037d375f77`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_funcspace_mixedq.py`](src/verify_funcspace_mixedq.py), [`lean/FuncspaceMixedq.lean`](lean/FuncspaceMixedq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ravi Dhiman ([arXiv:2612.03270](https://arxiv.org/abs/2612.03270), *Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization*) study Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization.

## Our Verified Contribution

1. **Universal mixed-precision savings proving assigning low bitwidth `bl <= bh` to `ll` insensitive layers while keeping `lh` sensitive layers at `bh` saves exact `ll * (bh - bl)` weight bits per parameter block (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Function-Space Sensitivity Mixed-Precision Quantization Bit-Budget Savings) (Python `0/0/0`, `5adc46037d375f77`):** exact-Q/integer verification.
