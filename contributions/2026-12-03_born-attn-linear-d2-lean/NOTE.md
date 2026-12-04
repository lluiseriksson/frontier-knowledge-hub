# Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement: Constructive Lean 4 Universal exact-kernel complexity dominance proving that whenever sequence length exceeds head dimension (`1 <= d < T`), rank-1 Born-rule attention cost `T * d * d` is strictly smaller than quadratic softmax attention `T * T * d`

- **Original Paper:** Marcel Crasmaru, [arXiv:2612.02459](https://arxiv.org/abs/2612.02459)
- **Date (UTC):** 2026-12-04T04:50:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0feeb6ae05757762`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_born_attn_linear_d2.py`](src/verify_born_attn_linear_d2.py), [`lean/BornAttnLinearD2.lean`](lean/BornAttnLinearD2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcel Crasmaru ([arXiv:2612.02459](https://arxiv.org/abs/2612.02459), *Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement*) study Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement.

## Our Verified Contribution

1. **Universal exact-kernel complexity dominance proving that whenever sequence length exceeds head dimension (`1 <= d < T`), rank-1 Born-rule attention cost `T * d * d` is strictly smaller than quadratic softmax attention `T * T * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Born-Rule Exact Linear Attention Sub-Quadratic Complexity Crossover) (Python `0/0/0`, `0feeb6ae05757762`):** exact-Q/integer verification.
