# Flip Graphs in Higher Dimensions (One-Step Multiplication): Constructive Lean 4 Universal Order-4 Flip Invariance, Strassen Rank-7 & Zero-Axiom [] 16-Basis Kernel

- **Original Paper:** Daniel Koyfman, [arXiv:2612.03901](https://arxiv.org/abs/2612.03901)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3b4df0337ec915e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_flip_graphs_higher_dim_tensors.py`](src/verify_flip_graphs_higher_dim_tensors.py), [`lean/FlipGraphsHigherDimTensors.lean`](lean/FlipGraphsHigherDimTensors.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Koyfman ([arXiv:2612.03901](https://arxiv.org/abs/2612.03901), *Flip Graphs in Higher Dimensions: Searching for One-Step Multiplication Algorithms*) generalizes flip-graph search for fast multiplication algorithms to arbitrary-order tensors computing multi-input products in one step.

## Our Verified Contribution

1. **Universal Order-4 Flip-Graph Move Invariance, Universal Strassen Rank-7 Exactness & Zero-Axiom `[]` 16-Basis Tensor Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that any order-4 flip rewrite `u*v1*w1*z + u*v2*w2*z = u*v1*(w1-w2)*z + u*(v1+v2)*w2*z` preserves multi-input tensors identically, proves Strassen's 7-multiplication algorithm for ALL `2x2` integer matrices, and kernel-verifies all 16 matrix basis pairs plus rank-2->1 collapse with zero axioms.
2. **Exact Order-4 Tensor Flip, Rank Reduction & Triple-Product `A*B*C` Audit (Python `0/0/0`):** verifies exact 16-entry order-4 tensor preservation under flip moves and exact Strassen `2x2` triple-product associativity.
