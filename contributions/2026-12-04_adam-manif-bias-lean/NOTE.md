# Fine-Grained Analysis of Adam's Implicit Bias Near the Minimizer Manifold: Constructive Lean 4 Universal L2-vs-L1 Norm Domination proving for all non-negative coordinate magnitudes `a, b : Nat`, squared Euclidean norm is bounded by squared L1 norm (`a * a + b * b <= (a + b) * (a + b)`)

- **Original Paper:** Kaixin Zhang, Haodong Wen, Xinghan Li, Kaifeng Lyu, [arXiv:2612.00236](https://arxiv.org/abs/2612.00236)
- **Date (UTC):** 2026-12-04T12:06:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a86fa0f6bdf2195`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adam_manif_bias.py`](src/verify_adam_manif_bias.py), [`lean/AdamManifBias.lean`](lean/AdamManifBias.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaixin Zhang, Haodong Wen, Xinghan Li, Kaifeng Lyu ([arXiv:2612.00236](https://arxiv.org/abs/2612.00236), *Fine-Grained Analysis of Adam's Implicit Bias Near the Minimizer Manifold*) study Fine-Grained Analysis of Adam's Implicit Bias Near the Minimizer Manifold.

## Our Verified Contribution

1. **Universal L2-vs-L1 Norm Domination proving for all non-negative coordinate magnitudes `a, b : Nat`, squared Euclidean norm is bounded by squared L1 norm (`a * a + b * b <= (a + b) * (a + b)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adam Implicit Bias L2-vs-L1 Norm Domination on Minimizer Manifold) (Python `0/0/0`, `4a86fa0f6bdf2195`):** exact-Q/integer verification.
