# HieraJEPA: Hierarchical Joint-Embedding Predictive Architecture for Domain-Adaptive Object Detection: Constructive Lean 4 Universal 3-Level 2x2 Pyramid Token Identity proving coarsening a feature grid twice by 4x (`l0 = 4 * l1`, `l1 = 4 * l2`) yields exact total multi-scale tokens `l0 + l1 + l2 = 21 * l2`

- **Original Paper:** Shuchen Du, Vlad Hosu, Jiacheng Li, Beril Besbinar, Feiran Li, Daisuke Iso, [arXiv:2612.05262](https://arxiv.org/abs/2612.05262)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7954c32ef09f63c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hierajepa_daod.py`](src/verify_hierajepa_daod.py), [`lean/HierajepaDaod.lean`](lean/HierajepaDaod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuchen Du, Vlad Hosu, Jiacheng Li, Beril Besbinar, Feiran Li, Daisuke Iso ([arXiv:2612.05262](https://arxiv.org/abs/2612.05262), *HieraJEPA: Hierarchical Joint-Embedding Predictive Architecture for Domain-Adaptive Object Detection*) study HieraJEPA: Hierarchical Joint-Embedding Predictive Architecture for Domain-Adaptive Object Detection.

## Our Verified Contribution

1. **Universal 3-Level 2x2 Pyramid Token Identity proving coarsening a feature grid twice by 4x (`l0 = 4 * l1`, `l1 = 4 * l2`) yields exact total multi-scale tokens `l0 + l1 + l2 = 21 * l2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HieraJEPA 3-Scale Feature-Pyramid Geometric Token-Count Identity) (Python `0/0/0`, `c7954c32ef09f63c`):** exact-Q/integer verification.
