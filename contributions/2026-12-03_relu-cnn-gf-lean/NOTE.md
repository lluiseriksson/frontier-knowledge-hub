# Alignment and Convergence Analyses of Gradient Flow in Two-Layer Convolutional Neural Networks: Constructive Lean 4 Universal ReLU positive-part theorem (`reluInt x := if 0 ≤ x then x else 0`)

- **Original Paper:** Wang Xiang, Saptarshi Chakraborty, [arXiv:2612.02304](https://arxiv.org/abs/2612.02304)
- **Date (UTC):** 2026-12-03T22:41:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df90d41cbd61c719`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relu_cnn_gf.py`](src/verify_relu_cnn_gf.py), [`lean/ReluCnnGf.lean`](lean/ReluCnnGf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wang Xiang, Saptarshi Chakraborty ([arXiv:2612.02304](https://arxiv.org/abs/2612.02304), *Alignment and Convergence Analyses of Gradient Flow in Two-Layer Convolutional Neural Networks*) study Alignment and Convergence Analyses of Gradient Flow in Two-Layer Convolutional Neural Networks.

## Our Verified Contribution

1. **Universal ReLU positive-part theorem (`reluInt x := if 0 ≤ x then x else 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Layer ReLU CNN Gradient Flow: Exact ReLU Signed Decomposition Law) (Python `0/0/0`, `df90d41cbd61c719`):** exact-Q/integer verification.
