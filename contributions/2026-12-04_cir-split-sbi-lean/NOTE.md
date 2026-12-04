# Exponentially Tilted SBI and Splitting Methods for Conditionally Affine Square-Root Diffusions: Constructive Lean 4 Universal Feller non-attainment margin law proving any CIR parameter tuple satisfying strict Feller condition `sigma * sigma < 2 * (kappa * theta)` has strictly positive boundary-repulsion margin (`1 <= 2 * (kappa * theta) - sigma * sigma`) and exact closure

- **Original Paper:** Petar Jovanovski, Andrew Golightly, Umberto Picchini, Massimiliano Tamborrino, [arXiv:2612.00208](https://arxiv.org/abs/2612.00208)
- **Date (UTC):** 2026-12-04T07:17:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3804a55ee4877ba7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cir_split_sbi.py`](src/verify_cir_split_sbi.py), [`lean/CirSplitSbi.lean`](lean/CirSplitSbi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Petar Jovanovski, Andrew Golightly, Umberto Picchini, Massimiliano Tamborrino ([arXiv:2612.00208](https://arxiv.org/abs/2612.00208), *Exponentially Tilted SBI and Splitting Methods for Conditionally Affine Square-Root Diffusions*) study Exponentially Tilted SBI and Splitting Methods for Conditionally Affine Square-Root Diffusions.

## Our Verified Contribution

1. **Universal Feller non-attainment margin law proving any CIR parameter tuple satisfying strict Feller condition `sigma * sigma < 2 * (kappa * theta)` has strictly positive boundary-repulsion margin (`1 <= 2 * (kappa * theta) - sigma * sigma`) and exact closure (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conditionally Affine Square-Root Diffusion Feller Boundary-Margin Identity) (Python `0/0/0`, `3804a55ee4877ba7`):** exact-Q/integer verification.
