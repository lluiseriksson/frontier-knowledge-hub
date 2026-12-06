# Noncommutative Quillen–Lichtenbaum Conjecture for Singular Schemes (arXiv:2604.27373)

- **Author:** Chunhui Wei (The University of Melbourne), *Noncommutative Quillen-Lichtenbaum Conjecture*, arXiv:2604.27373 (`math.AG`, `math.KT`).
- **Core Results:**
  1. **Singular Finite-Type Extension via $G$-Theory (`Theorem mainresult`):** Extends the Bloch–Kato / Voevodsky theorem (classical Quillen–Lichtenbaum conjecture for smooth varieties) to **arbitrary separated complex schemes $X$ of finite type** (not necessarily smooth!): proves for every integer $m \ge 1$ that the comparison map from Quillen/BGT algebraic $K$-theory of $\mathrm{coh}(X)$ ($G$-theory) to Blanc's topological $K$-theory of $D^b(\mathrm{coh}(X))$,
     $$K_n(\mathrm{coh}(X), \mathbb{Z}/m\mathbb{Z}) \longrightarrow K_n^{\mathrm{top}}(\mathrm{coh}(X), \mathbb{Z}/m\mathbb{Z}),$$
     is an **isomorphism for $n \ge \dim X - 1$** and a **monomorphism for $n = \dim X - 2$**.
  2. **Quillen–Lichtenbaum Dimension $\dim_{\mathrm{QL}}\mathcal{A}$ (`Section 1`, `Conjecture`):** Introduces the invariant $\dim_{\mathrm{QL}}\mathcal{A}$ for any $\mathbb{C}$-linear stable $\infty$-category $\mathcal{A}$ as the minimal threshold $d \ge 0$ for mod-$m$ algebraic-to-topological $K$-theory isomorphisms ($n \ge d - 1$) and monomorphisms ($n = d - 2$), conjecturing $\dim_{\mathrm{QL}}\mathcal{A} < \infty$ for all smooth $\mathbb{C}$-linear stable $\infty$-categories and semi-topological refinements.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_wei_noncommutative_quillen_lichtenbaum.py`) verifying exact Quillen–Lichtenbaum degree thresholds $n \ge \dim X - 1$ (iso) and $n = \dim X - 2$ (mono), Bott $2$-periodicity shifts on $KU^{-n}(X; \mathbb{Z}/m\mathbb{Z})$, and localization long exact sequences ($\dim Z \le \dim X - 1 \implies$ preserved QL threshold induction across smooth strata $U = X \setminus Z \subset X \hookleftarrow Z$).
  - Axiom-free Lean 4.36.0 formalization (`WeiNoncommutativeQuillenLichtenbaum.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
