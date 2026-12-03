# Operator Learning for Data Assimilation and Unique Continuation in PDEs: Constructive Lean 4 Universal 4-Source Residual Error Budget (eS+eQ+eO+eC <= 4*eps) & Zero-Axiom Graph-Norm Boundedness

- **Original Paper:** Aras Bacho, [arXiv:2612.02102](https://arxiv.org/abs/2612.02102)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1f7aa86f088d691`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_op_learn_uc_pde.py`](src/verify_op_learn_uc_pde.py), [`lean/OpLearnUcPde.lean`](lean/OpLearnUcPde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aras Bacho ([arXiv:2612.02102](https://arxiv.org/abs/2612.02102), *Operator Learning for Data Assimilation and Unique Continuation in PDEs*) establish graph-norm and conditional logarithmic/Holder stability and 4-source residual error bounds for operator learning across five linear PDEs.

## Our Verified Contribution

1. **Universal 4-Source Residual Error Budget (eS+eQ+eO+eC <= 4*eps) & Zero-Axiom Graph-Norm Boundedness (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 4-Term Error Budget & Sobolev Range Audit (Python `0/0/0`, `d1f7aa86f088d691`):** exact-Q/integer verification.
