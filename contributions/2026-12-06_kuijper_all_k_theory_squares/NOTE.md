# All $K$-Theory Is Squares $K$-Theory (Kuijper, `arXiv:2512.01813`)

- **Cycle:** `979`
- **Date:** `2026-12-06`
- **Paper:** *All $K$-theory is squares $K$-theory* (`main.tex`)
- **Author:** Josefien Kuijper
- **ArXiv:** `2512.01813` (`math.KT`, `math.AT`)
- **Primary Lemma:** `kuijper_all_k_theory_squares`
- **Verification:** `OVH Python (verify_kuijper_all_k_theory_squares.py, -W error) + Lean 4.36.0 (KuijperAllKTheorySquares.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Equivalence of Assembler and Squares $K$-Theory (`Theorem thmx:comparison`, `propx:K_square_vs_assembler`):**
   For any assembler $\mathcal{A}$ satisfying mild axioms (including Euclidean, spherical, and hyperbolic $G$-polytopes $\mathcal{P}^G_{X}$ and definable sets $\mathrm{Def}(R)$ in an o-minimal structure), constructs a minimal squares category with complements $\mathcal{C}^{\min}$ such that their $K$-theory spectra are canonically equivalent:
   $$K^\square(\mathcal{C}^{\min}) \simeq K(\mathcal{A}).$$
2. **$T_\bullet$ vs $S^\square_\bullet$ Equivalence (`Proposition propx:T_vs_Ssquare`):**
   For any squares category $\mathcal{C}$ with complements, $|T_\bullet \mathcal{C}| \simeq |S^\square_\bullet \mathcal{C}|$, unifying four-term distinguished square relations $[A] + [D] = [B] + [C]$ (`eq:intro_dist_square`) with Campbell–Zakharevich $S_\bullet$-constructions.
3. **Spectral Lift of Definable Euler Characteristic (`Section 1.3`):**
   Lifts $\chi(X) = \sum_i (-1)^{\dim(C_i)} \colon K_0(\mathrm{Def}(R)) \to \mathbb{Z}$ across distinguished o-minimal squares ($\chi(D) + \chi(B \cap C) = \chi(B) + \chi(C)$) to a map of $K$-theory spectra $K(\mathrm{Def}(R)) \to \mathcal{Z}$.
