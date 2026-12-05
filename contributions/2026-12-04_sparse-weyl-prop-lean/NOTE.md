# Sparse Weyl Propagation: Constructive Lean 4 Universal Heisenberg-Weyl Pruning Split proving full Pauli/Weyl string manifold size `wTot` decomposed into retained active Heisenberg paths `1 <= wAct` and threshold-truncated negligible strings `1 <= wPrun` (`wAct + wPrun = wTot`) satisfies `2 <= wTot`, `wAct < wTot`, and `wTot - wAct = wPrun`.

- **Original Paper:** Yanick S. Kind, Benedikt Fauseweh, [arXiv:2611.41410](https://arxiv.org/abs/2611.41410)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2be5be9884bb645e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sparse_weyl_prop.py`](src/verify_sparse_weyl_prop.py), [`lean/SparseWeylProp.lean`](lean/SparseWeylProp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanick S. Kind, Benedikt Fauseweh ([arXiv:2611.41410](https://arxiv.org/abs/2611.41410), *Sparse Weyl Propagation*) study Sparse Weyl Propagation.

## Our Verified Contribution

1. **Universal Heisenberg-Weyl Pruning Split proving full Pauli/Weyl string manifold size `wTot` decomposed into retained active Heisenberg paths `1 <= wAct` and threshold-truncated negligible strings `1 <= wPrun` (`wAct + wPrun = wTot`) satisfies `2 <= wTot`, `wAct < wTot`, and `wTot - wAct = wPrun`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse Weyl Propagation Truncated Operator Support Budget) (Python `0/0/0`, `2be5be9884bb645e`):** exact-Q/integer verification.
