# Sweep #3236 — TorchTangents: An Accessible Bridge for Architecture-Preconditioned Optimizers: Constructive Lean 4 Universal layer-preconditioner scaling bound proving structured per-layer spectral tangent updates (`cLay < cFull`) strictly reduce optimizer overhead across `1 <= L` neural network layers (`L * cLay < L * cFull`) (`arXiv:2612.03000`)

- **Date (UTC):** 2026-12-04T04:51:27Z
- **Original author(s):** Joshua DeOliveira, Elke Rundensteiner ([arXiv:2612.03000](https://arxiv.org/abs/2612.03000))
- **Contribution:** `contributions/2026-12-03_torchtang-precn-lean` (#3145)
- **Verification:** Python `0/0/0` (`f92b7694ea60b46d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal layer-preconditioner scaling bound proving structured per-layer spectral tangent updates (`cLay < cFull`) strictly reduce optimizer overhead across `1 <= L` neural network layers (`L * cLay < L * cFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TorchTangents Layer-Wise Spectral Preconditioning Complexity Dominance) (`0/0/0`):** exact arithmetic audit (`f92b7694ea60b46d`).
