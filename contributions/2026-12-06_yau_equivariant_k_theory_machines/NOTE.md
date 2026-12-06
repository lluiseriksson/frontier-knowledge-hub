# Donald Yau (arXiv:2511.07556) — Equivariant Algebraic K-Theories

- **Source:** [arXiv:2511.07556](https://arxiv.org/abs/2511.07556) (`EqK2.tex` & `chap/intro.tex`)
- **Author:** Donald Yau
- **Domain:** Equivariant K-Theory, Operads & Equivariant Stable Homotopy

## Core Results

1. **Full Comparison of Four Equivariant Algebraic K-Theory Machines (Summary & Parts I–IV):**
   Unifying and extending the nonequivariant May–Thomason and Elmendorf–Mandell equivalences, Yau constructs explicit chains of equivalences (for every finite group $G$) between orthogonal $G$-spectra produced by:
   - **Shimakawa equivariant $K$-theory** ($\mathcal{O}$-pseudoalgebras for $1$-connected $\mathrm{Cat}^G$-operads, via May–Merling–Osorno equivalent to Guillou–May $K$-theory);
   - **Yau's enriched multifunctorial equivariant $K$-theory** (preserving $E_\infty$ and $T_\infty$ operadic structures);
   - **GMMO $K$-theory** (Guillou–May–Merling–Osorno chaotic $E_\infty^G$-operad model, preserving nonsymmetric operad algebras and multiplicative BPQ structure); and
   - **Schwede's global equivariant $K$-theory** (tracking compatible $G$-actions across all finite groups simultaneously via parsummable categories).
2. **Categorical Processing & Homotopical Prolongation Architecture (`eqmachines`):**
   Isolates the three-stage pipeline—categorical processing to diagrams of equivariant categories, levelwise classifying space, and homotopical prolongation to orthogonal $G$-spectra—identifying strong $H$-theory and twisted products as the comparison bridges.

## Verification Summary

- `verify_yau_equivariant_k_theory_machines.py`: Exact finite-group Mackey functor and Burnside ring $K_0^G(\mathrm{pt}) \cong A(G)$ computations for $S_3$, $C_2 \times C_2$, and $C_6$: enumerates all subgroup conjugacy classes, constructs exact coset $G$-sets $G/H$ directly from group multiplication tables, computes the exact Burnside mark table $M_{K,H} = |(G/H)^K|$ and its nonzero rational determinant, and verifies exact product-decomposition ghost multiplicativity $G/H_1 \times G/H_2 = \bigoplus c_{H_1,H_2}^L [G/L]$.
- `YauEquivariantKTheoryMachines.lean`: 20 Lean 4.36.0 theorems formalizing orbit-stabilizer $G$-set cardinality identities $|G/H| \cdot |H| = |G|$, Burnside basis sizes, four-machine comparison chain transitivity, and orthogonal $G$-spectrum shift bounds (zero bad axioms, zero `omega`).
