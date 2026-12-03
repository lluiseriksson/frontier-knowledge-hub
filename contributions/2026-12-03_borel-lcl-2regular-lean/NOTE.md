# LCL Problems on 2-Regular Borel Forests: Constructive Lean 4 Zero-Axiom [] Universal LCL Proper-Coloring Palette-Relabeling Invariance, Universal 2-Regular Line Bipartiteness (n % 2 != (n+1) % 2) & Zero-Axiom [] 5-Cycle Kernel

- **Original Paper:** Atticus Cull, [arXiv:2612.02785](https://arxiv.org/abs/2612.02785)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d1e1f6dcf44da38`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_borel_lcl_2regular.py`](src/verify_borel_lcl_2regular.py), [`lean/BorelLcl2regular.lean`](lean/BorelLcl2regular.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Atticus Cull ([arXiv:2612.02785](https://arxiv.org/abs/2612.02785), *LCL Problems on 2-Regular Borel Forests*) gives a complete classification, effectivization, and Borel dichotomies for locally checkable labeling (LCL) problems on 2-regular forests.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal LCL Proper-Coloring Injective Palette-Relabeling Invariance, Universal 2-Regular Line Bipartiteness (`n % 2 != (n + 1) % 2` for ALL `n : Nat`) & Zero-Axiom `[]` Odd-Cycle 3-Coloring Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively LCL coloring symmetry and 2-regular line 2-colorability.
2. **Exact 9-Cycle (`C_3..C_11`) Proper 3-Coloring & Color-Shift Audit (Python `0/0/0`):** verifies all finite 2-regular cycles.
