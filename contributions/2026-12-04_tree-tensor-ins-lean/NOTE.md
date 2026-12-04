# Insertable Tensor Representations for Trees in PyTorch: Constructive Lean 4 Universal Tree-Insertion Invariant proving any tree satisfying `v = e + 1` preserves `v + k = (e + k) + 1` under batch insertion of `k` child nodes and strictly increases tensor row capacity when `k >= 1`

- **Original Paper:** Dhyan Aranha, Jérémie Marques, Carlos Simpson, [arXiv:2612.05561](https://arxiv.org/abs/2612.05561)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eaf6b9c260616032`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tree_tensor_ins.py`](src/verify_tree_tensor_ins.py), [`lean/TreeTensorIns.lean`](lean/TreeTensorIns.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dhyan Aranha, Jérémie Marques, Carlos Simpson ([arXiv:2612.05561](https://arxiv.org/abs/2612.05561), *Insertable Tensor Representations for Trees in PyTorch*) study Insertable Tensor Representations for Trees in PyTorch.

## Our Verified Contribution

1. **Universal Tree-Insertion Invariant proving any tree satisfying `v = e + 1` preserves `v + k = (e + k) + 1` under batch insertion of `k` child nodes and strictly increases tensor row capacity when `k >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Insertable Tree Tensor Node-Edge Euler Invariant) (Python `0/0/0`, `eaf6b9c260616032`):** exact-Q/integer verification.
