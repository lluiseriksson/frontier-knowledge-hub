# Sweep #4755 — Reluplex made more practical: Leaky ReLU: Constructive Lean 4 Universal Leaky-ReLU Exact Monotonicity proving for integer inputs `x1 <= x2` and positive negative-slope `1 <= a <= d`, scaled Leaky ReLU `lrelu a d x = if 0 <= x then d * x else a * x` is monotone (`lrelu a d x1 <= lrelu a d x2`) (`arXiv:2612.04451`)

- **Date (UTC):** 2026-12-04T18:58:23Z
- **Original author(s):** Jin Xu, Zishan Li, Bowen Du, Miaomiao Zhang, Jing Liu ([arXiv:2612.04451](https://arxiv.org/abs/2612.04451))
- **Contribution:** `contributions/2026-12-04_reluplex-leaky-lean` (#4609)
- **Verification:** Python `0/0/0` (`8cc805ba1be1f510`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Leaky-ReLU Exact Monotonicity proving for integer inputs `x1 <= x2` and positive negative-slope `1 <= a <= d`, scaled Leaky ReLU `lrelu a d x = if 0 <= x then d * x else a * x` is monotone (`lrelu a d x1 <= lrelu a d x2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Leaky ReLU Reluplex Piecewise-Linear Monotonicity Theorem) (`0/0/0`):** exact arithmetic audit (`8cc805ba1be1f510`).
