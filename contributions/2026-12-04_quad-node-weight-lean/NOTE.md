# An Exponentially Fitted Optimal Quadrature Formula With First Derivative in the Space $W_2^{(3,2)}(0,1)$: Constructive Lean 4 Universal quadrature-rule additivity proving evaluating a two-node integer-weighted quadrature `w1 * (f1 + g1) + w2 * (f2 + g2)` splits identically into `(w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2)`

- **Original Paper:** Abdullo R. Hayotov, Sarvarbek Z. Polvonov, [arXiv:2612.00947](https://arxiv.org/abs/2612.00947)
- **Date (UTC):** 2026-12-04T12:05:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02059ea70d44df6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quad_node_weight.py`](src/verify_quad_node_weight.py), [`lean/QuadNodeWeight.lean`](lean/QuadNodeWeight.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdullo R. Hayotov, Sarvarbek Z. Polvonov ([arXiv:2612.00947](https://arxiv.org/abs/2612.00947), *An Exponentially Fitted Optimal Quadrature Formula With First Derivative in the Space $W_2^{(3,2)}(0,1)$*) study An Exponentially Fitted Optimal Quadrature Formula With First Derivative in the Space $W_2^{(3,2)}(0,1)$.

## Our Verified Contribution

1. **Universal quadrature-rule additivity proving evaluating a two-node integer-weighted quadrature `w1 * (f1 + g1) + w2 * (f2 + g2)` splits identically into `(w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exponentially-Fitted Optimal Quadrature Linear-Functional Linearity) (Python `0/0/0`, `02059ea70d44df6b`):** exact-Q/integer verification.
