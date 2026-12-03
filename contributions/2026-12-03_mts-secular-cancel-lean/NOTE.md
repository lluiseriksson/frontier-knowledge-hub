# A Computable Multiple Time Scales Framework for Large Systems of Differential and Difference Equations: Constructive Lean 4 Universal Duffing Cubic-Normal-Form Secular-Term Cancellation & Strict Multiscale Hierarchy

- **Original Paper:** Ege Koroglu, Shobhit Jain, [arXiv:2612.01562](https://arxiv.org/abs/2612.01562)
- **Date (UTC):** 2026-12-03T17:03:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3849e0f6cd9ec49b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_mts_secular_cancel.py`](src/verify_mts_secular_cancel.py), [`lean/MtsSecularCancel.lean`](lean/MtsSecularCancel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ege Koroglu, Shobhit Jain ([arXiv:2612.01562](https://arxiv.org/abs/2612.01562), *A Computable Multiple Time Scales Framework for Large Systems of Differential and Difference Equations*) develop an algorithmic multiple time scales framework for large finite-dimensional weakly nonlinear oscillatory systems.

## Our Verified Contribution

1. **Universal Duffing Cubic-Normal-Form Secular-Term Cancellation & Strict Multiscale Hierarchy (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Lindstedt-Poincare / MTS Secular-Term Residual Audit (Python `0/0/0`, `3849e0f6cd9ec49b`):** exact-Q/integer verification.
