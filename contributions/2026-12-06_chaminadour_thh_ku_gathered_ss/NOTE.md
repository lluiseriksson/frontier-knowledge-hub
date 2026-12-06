# Maxime Chaminadour (arXiv:2511.02346) — A Computation of THH_*(ku) Using a Gathered Spectral Sequence

- **Source:** [arXiv:2511.02346](https://arxiv.org/abs/2511.02346) (`main.tex` & `begin.tex`)
- **Author:** Maxime Chaminadour (Université Paris 13 / Renmin University of China)
- **Domain:** Algebraic Topology, Topological Hochschild Homology & Spectral Sequences

## Core Results

1. **Lifting $\mathrm{THH}_*(\ell)$ to $\mathrm{THH}_*(ku)$ via Adams Relation $u^{p-1} = v_1$ (`begin.tex`):**
   Let $ku$ be the $p$-localized connective complex $K$-theory spectrum ($ku_* = P(u)$, $|u| = 2$) and $\ell$ its Adams summand ($\ell_* = P(v_1)$, $|v_1| = 2(p-1)$). Because direct comparison of $v_1$- and $u$-Bockstein spectral sequences over $H\mathbb{Z}_{(p)}$ kills differential-supporting classes, Chaminadour compares $\mathrm{THH}_*(\ell; H\mathbb{Z}_{(p)}) \to \mathrm{THH}_*(ku; ku/v_1)$ to determine the intermediate $v_1$-Bockstein spectral sequence $\mathrm{THH}_*(ku; ku/v_1) \otimes P(v_1) \Rightarrow \mathrm{THH}_*(ku)$.
2. **Gathered Spectral Sequence Technique (Sections 3–5):**
   Formalizes the correspondence of differentials between an exact couple and its step-skipped *gathered spectral sequence* (gathering multiple $u$-Bockstein pages into single $v_1$-Bockstein pages across $u^{p-1} = v_1$), completing the full algebraic computation of $\mathrm{THH}_*(ku)$ in terms of divided-power ($\Gamma$), exterior ($E$), and truncated polynomial ($P_{p-1}(u)$) algebras.

## Verification Summary

- `verify_chaminadour_thh_ku_gathered_ss.py`: Exact algebraic verification of divided-power multiplication $\gamma_i(x) \gamma_j(x) = \binom{i+j}{i} \gamma_{i+j}(x)$ (associativity and commutativity in $\Gamma(x)$ up to degree $12$), truncated Bott relation $P_{p-1}(u)$ over Adams summand degree $|v_1| = 2(p-1) = (p-1)|u|$ for primes $p \in \{2, 3, 5, 7, 11\}$, and exact gathered Bockstein filtration index dilation across $p$-local exact couples.
- `ChaminadourThhKuGatheredSs.lean`: 20 Lean 4.36.0 theorems formalizing Adams degree relation $|v_1| = (p - 1) \cdot 2$, gathered exact-couple filtration strides, divided-power degree addition, and Bockstein differential bidegree shifts (zero bad axioms, zero `omega`).
