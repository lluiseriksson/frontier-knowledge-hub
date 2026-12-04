# Design and Evaluation of Mamba Inference on a Programmable CGLA: Constructive Lean 4 Universal Linear-vs-Quadratic CGLA Compute Separation proving for sequence length `L >= 2` and state width `d >= 1`, Mamba recurrence cost `L * d` strictly beats quadratic sequence mixing `L * (L * d)`

- **Original Paper:** Takuto Ando, Yasuhiko Nakashima, [arXiv:2612.05664](https://arxiv.org/abs/2612.05664)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b767b2ba9206c80c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mamba_cgla_inf.py`](src/verify_mamba_cgla_inf.py), [`lean/MambaCglaInf.lean`](lean/MambaCglaInf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takuto Ando, Yasuhiko Nakashima ([arXiv:2612.05664](https://arxiv.org/abs/2612.05664), *Design and Evaluation of Mamba Inference on a Programmable CGLA*) study Design and Evaluation of Mamba Inference on a Programmable CGLA.

## Our Verified Contribution

1. **Universal Linear-vs-Quadratic CGLA Compute Separation proving for sequence length `L >= 2` and state width `d >= 1`, Mamba recurrence cost `L * d` strictly beats quadratic sequence mixing `L * (L * d)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mamba CGLA Linear-Time SSM vs Quadratic Attention Complexity Bound) (Python `0/0/0`, `b767b2ba9206c80c`):** exact-Q/integer verification.
