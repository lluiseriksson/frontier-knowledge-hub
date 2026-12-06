# Tjark Bantelmann (arXiv:2510.24298) — Segal Models for Equivariant Incomplete Infinite Loop Spaces

- **Source:** [arXiv:2510.24298](https://arxiv.org/abs/2510.24298) (`incomplete-Segal.tex`)
- **Author:** Tjark Bantelmann
- **Domain:** Equivariant Homotopy Theory, Indexing Systems & Infinite Loop Spaces

## Core Results

1. **Equivariant Incomplete Segal Infinite Loop Space Machines (`Theorem A`):**
   Models connective positive $\Omega$-$G$-spectra indexed on arbitrary incomplete $G$-universes $U$ via $\mathcal{I}$-special $\Gamma_{\mathcal{I}}$-$G$-spaces, generalizing both Segal's nonequivariant $\Gamma$-space machine (for the trivial indexing system $\mathcal{T}$) and Shimakawa's genuine equivariant $\Gamma_G$-$G$-space machine (for the complete indexing system $\mathcal{C}$).
2. **Disk-Like Indexing Systems, Transfer Systems & Compatibility:**
   Uses the compatibility between a $G$-universe $U$ (with isotropy family $\mathcal{F}_U = \{G_u \mid u \in U\}$) and a disk-like indexing system $\mathcal{I}$ ($\mathcal{F}_{\mathcal{I}} = \{H \mid G/H \in \mathcal{I}(G)\} = \mathcal{F}_U$), proving that admissible finite $G$-sets in $\mathcal{I}(G)$ govern the Segal maps inverted in $\Gamma_{\mathcal{I}}[G\mathrm{Top}_*]^{\mathcal{I}\text{-spc}} \to \Omega\mathrm{Sp}_{\mathrm{pc}}^{G,U}$, with direct application to Segal $K$-theory of normed permutative categories.

## Verification Summary

- `verify_bantelmann_incomplete_segal_loop_spaces.py`: Exact finite poset/transfer-system enumeration directly checking reflexivity, restriction closure, and transitivity on cyclic $p$-group subgroup lattices $C_{p^n}$ ($n=1,2,3 \implies$ Catalan numbers $2, 5, 14$) and Klein-$4$ / $C_6$ lattices ($9$ transfer systems on $C_6$); verifies Rubin disk-like/saturated orbit-admissibility compatibility and $\Gamma_{\mathcal{I}}$ admissible coset containment.
- `BantelmannIncompleteSegalLoopSpaces.lean`: 20 Lean 4.36.0 theorems formalizing Catalan transfer lattice sizes ($2, 5, 14$), $G$-representation sphere suspension sums $V \oplus W$, indexing-system inclusion bounds $\mathcal{T} \le \mathcal{I} \le \mathcal{C}$, and group-completion connectivity shifts (zero bad axioms, zero `omega`).
