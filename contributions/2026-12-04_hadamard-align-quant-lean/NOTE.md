# Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization: Constructive Lean 4 Universal 2x2 Hadamard-Parseval identity proving `(a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b)` for all integer weight pairs `(a, b)`

- **Original Paper:** Yun Ye, Zhaoqi Wu, Xueshu Wang, Cong Zhang, Zhonghua Sun, Yongbo Zhu, [arXiv:2612.01389](https://arxiv.org/abs/2612.01389)
- **Date (UTC):** 2026-12-04T09:45:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`51ef8e28699fad45`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hadamard_align_quant.py`](src/verify_hadamard_align_quant.py), [`lean/HadamardAlignQuant.lean`](lean/HadamardAlignQuant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yun Ye, Zhaoqi Wu, Xueshu Wang, Cong Zhang, Zhonghua Sun, Yongbo Zhu ([arXiv:2612.01389](https://arxiv.org/abs/2612.01389), *Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization*) study Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization.

## Our Verified Contribution

1. **Universal 2x2 Hadamard-Parseval identity proving `(a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b)` for all integer weight pairs `(a, b)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Greedy Hadamard-Alignment 2x2 Walsh-Hadamard Energy Conservation) (Python `0/0/0`, `51ef8e28699fad45`):** exact-Q/integer verification.
