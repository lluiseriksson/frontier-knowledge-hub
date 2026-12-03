# Density Elimination for Involutive Uninorm Logic: Constructive Lean 4 Universal Involutive-Negation Laws & Fixed-Point Symmetry, Universal Lexicographic Separation-Measure Strict Order & Zero-Axiom [] IUL Kernel

- **Original Paper:** SanMin Wang, [arXiv:2612.03082](https://arxiv.org/abs/2612.03082)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53bd0a1d6dd9deec`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_iul_density_elimination.py`](src/verify_iul_density_elimination.py), [`lean/IulDensityElimination.lean`](lean/IulDensityElimination.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

SanMin Wang ([arXiv:2612.03082](https://arxiv.org/abs/2612.03082), *A Simplified Proof of Density Elimination for Involutive Uninorm Logic*) proves strong density admissibility and standard completeness for involutive uninorm logic using a two-coordinate lexicographic separation induction.

## Our Verified Contribution

1. **Universal Involutive-Negation Laws (`neg M (neg M x) = x`, antitonicity `x <= y -> neg M y <= neg M x`, fixed-point characterization `neg M x = x <-> 2*x = M`), Universal Lexicographic Separation Measure Irreflexivity & Transitivity & Zero-Axiom `[]` `M=10` IUL Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the algebraic involution and lexicographic descent order.
2. **`M=10` Involution Order-Reversal & 4-Step Separation Lexicographic Descent Chain Audit (Python `0/0/0`):** certifies exact termination and involution properties.
