# Rescaling shapes the geometry and dynamics of learning in ReLU networks: Constructive Lean 4 Universal ReLU Rescaling & Balanced-Norm AM-GM Theorem proving positive scaling preserves bilinear path product `(c * a) * b = a * (c * b)` and total squared weight norm always obeys `2 * (a * b) <= a * a + b * b` in `Int`

- **Original Paper:** Pierrick Leroy, Marco Nurisso, Francesco Vaccarino, [arXiv:2612.06200](https://arxiv.org/abs/2612.06200)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6ba629491a52a02`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relu_rescale_gd.py`](src/verify_relu_rescale_gd.py), [`lean/ReluRescaleGd.lean`](lean/ReluRescaleGd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pierrick Leroy, Marco Nurisso, Francesco Vaccarino ([arXiv:2612.06200](https://arxiv.org/abs/2612.06200), *Rescaling shapes the geometry and dynamics of learning in ReLU networks*) study Rescaling shapes the geometry and dynamics of learning in ReLU networks.

## Our Verified Contribution

1. **Universal ReLU Rescaling & Balanced-Norm AM-GM Theorem proving positive scaling preserves bilinear path product `(c * a) * b = a * (c * b)` and total squared weight norm always obeys `2 * (a * b) <= a * a + b * b` in `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReLU Rescaling Symmetry Path-Product Invariance & AM-GM Norm Lower Bound) (Python `0/0/0`, `d6ba629491a52a02`):** exact-Q/integer verification.
