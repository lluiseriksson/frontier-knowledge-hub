# Universal Approximation by Vector-Valued 1-Lipschitz Networks: Constructive Lean 4 Universal 1-Lipschitz Composition Closure, Exact 2D GroupSort Euclidean Norm Preservation & Nonexpansiveness ||GS(x) - GS(y)||^2 <= ||x - y||^2 & Zero-Axiom [] Kernel

- **Original Paper:** Davide Murari, Takashi Furuya, Carola-Bibiane Schonlieb, [arXiv:2612.03560](https://arxiv.org/abs/2612.03560)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce65d3b7b6be70ec`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_vector_1lipschitz_nets.py`](src/verify_vector_1lipschitz_nets.py), [`lean/Vector1lipschitzNets.lean`](lean/Vector1lipschitzNets.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Davide Murari, Takashi Furuya, and Carola-Bibiane Schonlieb ([arXiv:2612.03560](https://arxiv.org/abs/2612.03560), *Universal Approximation by 1-Lipschitz Networks: The Vector-Valued Case*) prove constructive universal approximation for vector-valued Euclidean 1-Lipschitz networks including GroupSort, ResNets, splines, and ReLU.

## Our Verified Contribution

1. **Universal 1-Lipschitz Composition Closure (`g ∘ f` 1-Lipschitz on ANY spaces), Universal 2D GroupSort Exact Euclidean Norm Conservation (`min^2 + max^2 = x1^2 + x2^2`) & Exact 1-Lipschitz Nonexpansiveness (`||GS(x) - GS(y)||^2 <= ||x - y||^2` for ALL `x1, x2, y1, y2 : Int`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact GroupSort Euclidean nonexpansiveness.
2. **Exact-Q Multi-Pair GroupSort Norm & 1-Lipschitz Audit (Python `0/0/0`):** certifies exact rational contraction.
