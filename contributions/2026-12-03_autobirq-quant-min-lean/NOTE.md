# Auto-BiRQ: Automatic Self-Label Selection Bilevel Random Quantization for Speech SSL: Constructive Lean 4 Universal 2-codeword quantization optimality proving nearest-atom distortion `min(|z - c1|, |z - c2|)` is bounded above by both individual codeword distances and vanishes when `z` matches either atom

- **Original Paper:** Liuyuan Jiang, Xiaodong Cui, Brian Kingsbury, Tianyi Chen, Lisha Chen, [arXiv:2612.00731](https://arxiv.org/abs/2612.00731)
- **Date (UTC):** 2026-12-04T02:34:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2878577100a263d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autobirq_quant_min.py`](src/verify_autobirq_quant_min.py), [`lean/AutobirqQuantMin.lean`](lean/AutobirqQuantMin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liuyuan Jiang, Xiaodong Cui, Brian Kingsbury, Tianyi Chen, Lisha Chen ([arXiv:2612.00731](https://arxiv.org/abs/2612.00731), *Auto-BiRQ: Automatic Self-Label Selection Bilevel Random Quantization for Speech SSL*) study Auto-BiRQ: Automatic Self-Label Selection Bilevel Random Quantization for Speech SSL.

## Our Verified Contribution

1. **Universal 2-codeword quantization optimality proving nearest-atom distortion `min(|z - c1|, |z - c2|)` is bounded above by both individual codeword distances and vanishes when `z` matches either atom (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Auto-BiRQ Random-Projection Codebook Nearest-Atom Optimality) (Python `0/0/0`, `e2878577100a263d`):** exact-Q/integer verification.
