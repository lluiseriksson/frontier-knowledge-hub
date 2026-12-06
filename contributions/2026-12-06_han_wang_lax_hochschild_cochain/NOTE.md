# Lax Functoriality of Hochschild Cochain Complex via `B_\infty`-Span Bicategories

- **arXiv:** [2509.14620](https://arxiv.org/abs/2509.14620)
- **Authors:** Yang Han, Xukun Wang
- **Domain:** Homological Algebra, Higher Category Theory & dg Categories
- **Theorem Target (`#1047`):** Theorems `Thm-Const-Bicat`, `Thm-LaxFuntor-HomotopyCat-B-Inf`, and `Thm-LaxFuntor-DerCat-B-Inf` (*Lax functoriality of Hochschild cochain complex*)

## Core Results Captured

1. **Obstruction to Strict Functoriality & Upper Triangular Center Failure:**
   Even on ordinary algebras, $Z(T_2(k)) \cong k$ has rank $1$ while the diagonal subalgebra $S = k \times k \hookrightarrow T_2(k) \twoheadrightarrow k \times k$ has $\dim Z(S) = 2$, preventing $HH^0$ and $C^\bullet$ from forming strict functors on `alg` or `dgcat`.
2. **Span Bicategories from Model Categories & `B_\infty`-Algebras (Theorem `Thm-Const-Bicat`):**
   Constructs bicategories $B_\infty\text{-}\mathrm{span}^2$ and $\mathsf{G}\text{-}\mathrm{Span}^2$ of $B_\infty$-algebras and Gerstenhaber algebras from fibrant/cofibrant span compositions, showing cohomology induces a colax functor $H: B_\infty\text{-}\mathrm{span}^2 \to \mathsf{G}\text{-}\mathrm{Span}^2$ turning into a genuine lax functor on the 1-skeleton $\overline{B_\infty\text{-}\mathrm{span}^2_{\mathrm{raf}}}$.
3. **Global Lax Functoriality of Hochschild Cochains (Theorems `Thm-LaxFuntor-HomotopyCat-B-Inf`, `Thm-LaxFuntor-DerCat-B-Inf`):**
   Using Keller's upper triangular matrix dg category $T_X = \begin{pmatrix} \mathcal{A} & X \\ 0 & \mathcal{B} \end{pmatrix}$ for dg bimodules $X$, proves $C: \mathrm{dg}\mathcal{C}\mathcal{A}\mathcal{T} \to B_\infty\text{-}\mathrm{span}^2$ is a global lax functor (`X -> (C(A) <- C(T_X) -> C(B))`), extending Keller's restricted functoriality on `dgcat_ff` / `Hmo_ff` to ALL dg categories, algebras, and derived bimodules.

## Verification Artifacts

- `verify_han_wang_lax_hochschild_cochain.py`: Zero-float stdlib Python check verifying (1) explicit center dimension collapse $\dim Z(T_n(\mathbb{F}_p)) = 1 < n = \dim Z(D_n(\mathbb{F}_p))$ for $n = 2..5$ and upper triangular matrix dg category $T_X$ associativity / Morita pullback compatibility, and (2) exact Gerstenhaber shifted Lie-Leibniz identities (`|[a, b]| = |a| + |b| - 1`) on $T_2$ derivations and inner cochains.
- `HanWangLaxHochschildCochain.lean`: Lean 4.36.0 formalization of 20 Gerstenhaber degree-shift `a + b - 1`, upper triangular block dimension `a + x + b`, and span pullback identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
