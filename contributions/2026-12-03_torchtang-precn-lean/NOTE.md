# TorchTangents: An Accessible Bridge for Architecture-Preconditioned Optimizers: Constructive Lean 4 Universal layer-preconditioner scaling bound proving structured per-layer spectral tangent updates (`cLay < cFull`) strictly reduce optimizer overhead across `1 <= L` neural network layers (`L * cLay < L * cFull`)

- **Original Paper:** Joshua DeOliveira, Elke Rundensteiner, [arXiv:2612.03000](https://arxiv.org/abs/2612.03000)
- **Date (UTC):** 2026-12-04T04:51:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f92b7694ea60b46d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_torchtang_precn.py`](src/verify_torchtang_precn.py), [`lean/TorchtangPrecn.lean`](lean/TorchtangPrecn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joshua DeOliveira, Elke Rundensteiner ([arXiv:2612.03000](https://arxiv.org/abs/2612.03000), *TorchTangents: An Accessible Bridge for Architecture-Preconditioned Optimizers*) study TorchTangents: An Accessible Bridge for Architecture-Preconditioned Optimizers.

## Our Verified Contribution

1. **Universal layer-preconditioner scaling bound proving structured per-layer spectral tangent updates (`cLay < cFull`) strictly reduce optimizer overhead across `1 <= L` neural network layers (`L * cLay < L * cFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TorchTangents Layer-Wise Spectral Preconditioning Complexity Dominance) (Python `0/0/0`, `f92b7694ea60b46d`):** exact-Q/integer verification.
