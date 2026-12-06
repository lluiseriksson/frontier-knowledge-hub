# Paul Laubie (arXiv:2510.23547) — Homological Freeness Criterion for Operadic Modules and Cohen–Macaulay Posets

- **Source:** [arXiv:2510.23547](https://arxiv.org/abs/2510.23547) (`main.tex`)
- **Author:** Paul Laubie
- **Domain:** Algebraic Operads, Koszul Duality & Poset Homology

## Core Results

1. **Reversed Koszul Cobar Freeness Criterion (`crl:main`):**
   Given a morphism $\mathcal{P} \to \mathcal{Q}$ of Koszul graded operads, $\mathcal{Q}$ is free as a left (resp. right) $\mathcal{P}$-module iff the homology of $\mathbf{\Omega}(\mathcal{P}^\text{¡}, \mathcal{Q}^\text{¡}, \bbone)$ (resp. $\mathbf{\Omega}(\bbone, \mathcal{Q}^\text{¡}, \mathcal{P}^\text{¡})$) is concentrated on the diagonal, in which case that diagonal homology computes the operadic space of $\mathcal{P}$-module generators of $\mathcal{Q}$.
2. **Applications to Lie-Operads & Cohen–Macaulay Partition Posets (`thm:pl`, `thm:dlie`, `thm:postl`):**
   Answering open questions of Delcroix-Oger and Dupont, Laubie proves:
   - $\Pi_+^{\mathrm{Perm}}$ has homology isomorphic (up to suspension) to the free tensor algebra $\mathcal{T}(\mathrm{CycLie})$;
   - $^{\mathrm{Com}_2}\Pi^+$ and $\Pi_+^{\mathrm{Com}_2}$ are Cohen–Macaulay;
   - $\Pi_+^{\mathrm{ComTriAss}}$ is Cohen–Macaulay with homology isomorphic (up to suspension) to the magma operad $\mathrm{Mag}$ (planar binary trees / Catalan numbers).

## Verification Summary

- `verify_laubie_koszul_operad_freeness_posets.py`: Exact rational (`Fraction`) operadic exponential generating function Koszul-duality tests (`e_P(-e_{P!}(-t)) == t` up to degree $9$) for $(\mathrm{Com}, \mathrm{Lie})$, $(\mathrm{Ass}, \mathrm{Ass})$, $(\mathrm{Perm}, \mathrm{PreLie})$, and $(\mathrm{ComTriAss}, \mathrm{PostLie})$, alongside exact $\dim \mathrm{Lie}(n) = (n-1)!$, $\dim \mathrm{PreLie}(n) = n^{n-1}$, $\dim \mathrm{Perm}(n) = n$, $\dim \mathrm{Mag}(n) = C_{n-1}$, and partition lattice Möbius function checks!
- `LaubieKoszulOperadFreenessPosets.lean`: 20 Lean 4.36.0 theorems formalizing Koszul arity compositions, Lie $(n-1)!$ vs Ass $n!$ bounds, Cayley PreLie tree exponent laws, Catalan Magma dimensions, and diagonal cobar concentration degrees (zero bad axioms, zero `omega`).
