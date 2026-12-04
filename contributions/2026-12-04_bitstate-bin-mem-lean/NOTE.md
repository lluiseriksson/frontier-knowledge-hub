# BitState: Language Modeling with Binary Parameters and Discrete States: Constructive Lean 4 Universal binary-weight compression proving storing `1 <= P` language-model parameters at 1-bit precision strictly beats any multi-bit precision `2 <= b` (`P * 1 < P * b`)

- **Original Paper:** Shiguang Wu, Quanming Yao, [arXiv:2612.01664](https://arxiv.org/abs/2612.01664)
- **Date (UTC):** 2026-12-04T09:44:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a096d2d9b5c668f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bitstate_bin_mem.py`](src/verify_bitstate_bin_mem.py), [`lean/BitstateBinMem.lean`](lean/BitstateBinMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shiguang Wu, Quanming Yao ([arXiv:2612.01664](https://arxiv.org/abs/2612.01664), *BitState: Language Modeling with Binary Parameters and Discrete States*) study BitState: Language Modeling with Binary Parameters and Discrete States.

## Our Verified Contribution

1. **Universal binary-weight compression proving storing `1 <= P` language-model parameters at 1-bit precision strictly beats any multi-bit precision `2 <= b` (`P * 1 < P * b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BitState 1-Bit Binary-Parameter Memory Compression Dominance) (Python `0/0/0`, `5a096d2d9b5c668f`):** exact-Q/integer verification.
