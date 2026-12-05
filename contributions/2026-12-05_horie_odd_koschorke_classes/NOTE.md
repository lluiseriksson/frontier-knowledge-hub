# Odd Koschorke Classes in Self-Adjoint Fredholm $K^1$-Theory (arXiv:2605.24205)

- **Author:** Kyouhei Horie (Institute of Science Tokyo), *Odd Koschorke Classes*, arXiv:2605.24205 (`math.KT`).
- **Core Results:**
  1. **Universal Odd Koschorke Classes & Half-Integer Chern Factorization (`Theorem thm:intro-universal-odd-koschorke`):** On Atiyah–Singer's classifying space $\mathrm{Fred}_{\mathrm{sa}}^1$ for $K^1$, studies the kernel-dimension-$p$ strata $A_p^{\mathrm{sa}} = \{A \in \mathrm{Fred}_{\mathrm{sa}}^1 \mid \dim_{\mathbb{C}}\ker A = p\}$ of real codimension $p^2$ and constructs $k_p^{\mathrm{odd}} \in H^{p^2}(\mathrm{Fred}_{\mathrm{sa}}^1)$; proves the exact factorization
     $$k_p^{\mathrm{odd}} = c_{1/2} c_{3/2} \cdots c_{(2p-1)/2} \quad \Big(\sum_{m=0}^{p-1}(2m+1) = p^2\Big)$$
     using Cibotaru's quasi-manifold framework (completing the odd mirror of the even Hankel determinant $k_{p,q} = \det(c_{p-i+j})$ of real codimension $2pq$).
  2. **Avoidance / Homotopy Kernel Bound & Twisted Odd $K$-Theory:** Proves $\dim_{\mathbb{C}}\ker A_x < p$ everywhere implies $\chi_p^{\mathrm{odd}}(A) = 0$, and conversely $\chi_p^{\mathrm{odd}}(A) = 0$ allows homotoping $A|_{X^{(p^2)}}$ off $A_p^{\mathrm{sa}}$ on the $p^2$-skeleton $X^{(p^2)}$; realizes real-coefficient characteristic classes for odd twisted $K$-theory and expands super-Virasoro singular vectors in generalized Koschorke bases.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_horie_odd_koschorke_classes.py`) verifying exact degree identity $\sum_{m=0}^{p-1}(2m+1) = p^2$ for all $p \le 40$, even Hankel matrix degree sums $\sum_{i=1}^q (2(p - i + \pi(i)))$ = $2pq$ (constant determinant degree $2pq$ across all $S_q$ permutations!), and Schur/partition weights indexing generalized Koschorke classes on finite Grassmannians / self-adjoint matrices.
  - Axiom-free Lean 4.36.0 formalization (`HorieOddKoschorkeClasses.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
