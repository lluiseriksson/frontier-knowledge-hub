# Euler-LUT: Deep Unfolding with Complex Lookup Priors for Pansharpening: Constructive Lean 4 Universal complex-phase norm non-negativity proving the squared magnitude `re * re + im * im` of any Euler-LUT complex feature `(re, im)` is constructively non-negative (`0 <= re * re + im * im`)

- **Original Paper:** Mengting Ma, Anqi Zhu, Jiaxin Li, Zhaoyan Pan, Luanbo Wan, Yisen Zeng, [arXiv:2612.01221](https://arxiv.org/abs/2612.01221)
- **Date (UTC):** 2026-12-04T09:45:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f936047edc98ccc6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eulerlut_pansharp.py`](src/verify_eulerlut_pansharp.py), [`lean/EulerlutPansharp.lean`](lean/EulerlutPansharp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengting Ma, Anqi Zhu, Jiaxin Li, Zhaoyan Pan, Luanbo Wan, Yisen Zeng ([arXiv:2612.01221](https://arxiv.org/abs/2612.01221), *Euler-LUT: Deep Unfolding with Complex Lookup Priors for Pansharpening*) study Euler-LUT: Deep Unfolding with Complex Lookup Priors for Pansharpening.

## Our Verified Contribution

1. **Universal complex-phase norm non-negativity proving the squared magnitude `re * re + im * im` of any Euler-LUT complex feature `(re, im)` is constructively non-negative (`0 <= re * re + im * im`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Euler-LUT Complex Lookup-Prior Brahmagupta-Fibonacci Norm Identity) (Python `0/0/0`, `f936047edc98ccc6`):** exact-Q/integer verification.
