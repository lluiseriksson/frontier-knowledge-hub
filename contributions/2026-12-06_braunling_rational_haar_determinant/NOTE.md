# Cycle #1016 - Oliver Braunling (arXiv:2510.10816): Rationality of Haar Determinant Functors Without Real Summands

- **Source:** arXiv:2510.10816 (*Without real vector spaces all regulators are rational*, Oliver Braunling).
- **Topic:** Proof that restricting the universal determinant functor (Haar measure $Ha$) on locally compact abelian groups to vector-free LCA groups $\mathsf{LCA}_{\mathrm{vf}}$ (groups with no direct summand isomorphic to $\mathbb{R}$) factors uniquely through $\mathsf{Tors}(\mathbb{Q}_{>0}^{\times})$, making all regulator comparisons necessarily rational.
- **Key Verified Facts:**
  - Exact `Fraction` (zero-float) verification of root measures $\mu_{\mathrm{root}}^C$ for compact open subgroups $C \hookrightarrow X \twoheadrightarrow X/C$, zig-zag independence $\mu_{\mathrm{root}}^C / \mu_{\mathrm{root}}^{C'} = [C : C \cap C'] / [C' : C \cap C'] \in \mathbb{Q}_{>0}^{\times}$, and Deligne exact sequence functoriality.
  - Explicit valuation scaling check on $\mathbb{Q}_5^A \oplus \mathbb{Q}_3^C$ ($5^{-A}$ scaling factor for $\cdot 5$) and exact cancellation when balanced with real summand $\mathbb{R}^B$ ($B = A$).
  - 20 Lean 4 theorems formally check subgroup index zig-zag ratios, $p$-adic valuation scaling exponents, and filtration additivity in pure constructive `Nat`.
