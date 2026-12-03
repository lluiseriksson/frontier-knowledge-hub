# CSM Classes of Open Type-A Quiver Loci in Arbitrary Orientation: Constructive Lean 4 Universal A_2 Orbit Dimension+Codimension Law, Gabriel Triangular Step & Zero-Axiom [] Stratification Kernel

- **Original Paper:** Moriah Elkin, [arXiv:2612.03952](https://arxiv.org/abs/2612.03952)
- **Date (UTC):** 2026-12-03T09:22:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e3aabaa827df36e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_typea_quiver_loci_csm.py`](src/verify_typea_quiver_loci_csm.py), [`lean/TypeAQuiverLociCSM.lean`](lean/TypeAQuiverLociCSM.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moriah Elkin ([arXiv:2612.03952](https://arxiv.org/abs/2612.03952), *Four formulas for CSM classes of open quiver loci in arbitrary orientation*) establishes four explicit formulas for Chern-Schwartz-MacPherson classes of open type-A quiver loci across arbitrary edge orientations.

## Our Verified Contribution

1. **Universal Type-`A_2` Quiver Orbit Dimension+Codimension Identity `r*(a+b-r) + (a-r)*(b-r) = a*b`, Universal Gabriel Type-`A_n` Indecomposable Triangular Step & Zero-Axiom `[]` Stratification Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact orbit-codimension partition of `Hom(C^a, C^b)` and the Gabriel count step `(n+1)*(n+2) = n*(n+1) + 2*(n+1)`, plus a zero-axiom `(3,4)` stratification and `A_6 = 21` kernel.
2. **Gabriel `A_1..A_{12}`, `A_2` Orbit Codimension & Type-`A_3` Frobenius Rank-Array Audit (Python `0/0/0`):** certifies exact Gabriel interval counts, `A_2` orbit stratification, and `A_3` matrix-rank admissibility.
