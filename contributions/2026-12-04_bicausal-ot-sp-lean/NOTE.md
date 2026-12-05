# Tractable Schrödinger equations for sparse bicausal optimal transport: Constructive Lean 4 Universal Bicausal-Sparsity Compute Reduction proving sparse transition support `sSp < sFull` over `1 <= T` time steps strictly reduces dynamic-programming coupling entries `T * sSp < T * sFull` by `T * (sFull - sSp)`

- **Original Paper:** Linn Engström, Sigrid Källblad, [arXiv:2612.05303](https://arxiv.org/abs/2612.05303)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24efaa645f180458`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bicausal_ot_sp.py`](src/verify_bicausal_ot_sp.py), [`lean/BicausalOtSp.lean`](lean/BicausalOtSp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linn Engström, Sigrid Källblad ([arXiv:2612.05303](https://arxiv.org/abs/2612.05303), *Tractable Schrödinger equations for sparse bicausal optimal transport*) study Tractable Schrödinger equations for sparse bicausal optimal transport.

## Our Verified Contribution

1. **Universal Bicausal-Sparsity Compute Reduction proving sparse transition support `sSp < sFull` over `1 <= T` time steps strictly reduces dynamic-programming coupling entries `T * sSp < T * sFull` by `T * (sFull - sSp)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse Bicausal Optimal-Transport Coupling-Support Savings) (Python `0/0/0`, `24efaa645f180458`):** exact-Q/integer verification.
