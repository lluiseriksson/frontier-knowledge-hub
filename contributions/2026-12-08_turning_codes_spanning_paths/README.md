# Turning Codes of Spanning Paths in Point Sets (`arXiv:2612.11185`)

- **Paper:** *Turning Codes of Spanning Paths in Point Sets* — Todor Antić, Mahmoud Elashmawi, Jelena Glišić, Morteza Saghafian, Josef Tkadlec, Carola Wenk (`math.CO`, `cs.CG`).
- **Core results verified:**
  1. **Convex position enumeration (`Theorem 1`):** On any convex $n$-gon, the $L$-zigzag ($LRLR\dots$) and $R$-zigzag ($RLRL\dots$) codes each appear exactly $n$ times; every other code appears at least $n(n-2)$ times; the sum across all $2^{n-2}$ turning codes equals $n!$.
  2. **Mirror involution & zigzag asymmetry:** Path reversal $\overleftarrow{P}$ sends code $w$ to its reversed complement $\bar{w}$, yet mirror codes need not have equal frequencies on non-convex sets (verified on an explicit $8$-point parabolic perturbation yielding unequal $L$- and $R$-zigzag counts).
  3. **Peeling Lemma & geometric edge decomposition:** Constructive convex-hull peeling realizes every code $w \in \{L,R\}^{n-2}$ as a plane spanning path from any hull vertex; wheel point sets yield $2(n-1)$ zigzags; complete-graph decomposition count satisfies $(n/2)(n-1) = \binom{n}{2}$ for even $n$.
- **Artifacts:**
  - Exact zero-float integer determinant verifier: [verify_turning_codes_spanning_paths.py](./verify_turning_codes_spanning_paths.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [TurningCodesSpanningPaths.lean](./lean/TurningCodesSpanningPaths.lean)
