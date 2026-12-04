# Reluplex made more practical: Leaky ReLU: Constructive Lean 4 Universal Leaky-ReLU Exact Monotonicity proving for integer inputs `x1 <= x2` and positive negative-slope `1 <= a <= d`, scaled Leaky ReLU `lrelu a d x = if 0 <= x then d * x else a * x` is monotone (`lrelu a d x1 <= lrelu a d x2`)

- **Original Paper:** Jin Xu, Zishan Li, Bowen Du, Miaomiao Zhang, Jing Liu, [arXiv:2612.04451](https://arxiv.org/abs/2612.04451)
- **Date (UTC):** 2026-12-04T18:58:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8cc805ba1be1f510`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reluplex_leaky.py`](src/verify_reluplex_leaky.py), [`lean/ReluplexLeaky.lean`](lean/ReluplexLeaky.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin Xu, Zishan Li, Bowen Du, Miaomiao Zhang, Jing Liu ([arXiv:2612.04451](https://arxiv.org/abs/2612.04451), *Reluplex made more practical: Leaky ReLU*) study Reluplex made more practical: Leaky ReLU.

## Our Verified Contribution

1. **Universal Leaky-ReLU Exact Monotonicity proving for integer inputs `x1 <= x2` and positive negative-slope `1 <= a <= d`, scaled Leaky ReLU `lrelu a d x = if 0 <= x then d * x else a * x` is monotone (`lrelu a d x1 <= lrelu a d x2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Leaky ReLU Reluplex Piecewise-Linear Monotonicity Theorem) (Python `0/0/0`, `8cc805ba1be1f510`):** exact-Q/integer verification.
