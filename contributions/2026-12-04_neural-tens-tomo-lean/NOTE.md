# Neural Tensor Tomography: implicit neural fields for X-ray scattering of nanostructured materials: Constructive Lean 4 Universal Symmetric-Tensor Degree-of-Freedom Bound proving `2 * dof = d * (d + 1)` with `d >= 1` satisfies `d <= dof` (strictly compressing `d * d` full components when `d >= 2`)

- **Original Paper:** Luis Barba, Benjamin Béjar, Marianne Liebi, [arXiv:2612.00272](https://arxiv.org/abs/2612.00272)
- **Date (UTC):** 2026-12-04T12:06:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ac580e138c6b733`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neural_tens_tomo.py`](src/verify_neural_tens_tomo.py), [`lean/NeuralTensTomo.lean`](lean/NeuralTensTomo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luis Barba, Benjamin Béjar, Marianne Liebi ([arXiv:2612.00272](https://arxiv.org/abs/2612.00272), *Neural Tensor Tomography: implicit neural fields for X-ray scattering of nanostructured materials*) study Neural Tensor Tomography: implicit neural fields for X-ray scattering of nanostructured materials.

## Our Verified Contribution

1. **Universal Symmetric-Tensor Degree-of-Freedom Bound proving `2 * dof = d * (d + 1)` with `d >= 1` satisfies `d <= dof` (strictly compressing `d * d` full components when `d >= 2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural Tensor Tomography Symmetric Tensor DOF Identity) (Python `0/0/0`, `3ac580e138c6b733`):** exact-Q/integer verification.
