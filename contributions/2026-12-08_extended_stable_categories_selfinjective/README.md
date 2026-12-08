# Extended Stable Categories & Indecomposable-Finiteness of Selfinjective Algebras (`arXiv:2612.10601`)

- **Paper:** *Extended stable categories: an application to indecomposable-finiteness of extended module categories of selfinjective algebras* — Naoya Hiramae (`math.RT`, `math.CT`).
- **Core results verified:**
  1. **Complete indecomposable-finiteness classification (`Theorem 1.4` / `Theorem 5.8`, `Proposition 5.4`, `Proposition 5.5`):** Let $\Lambda$ be a finite-dimensional connected non-semisimple selfinjective algebra over an algebraically closed field and $m \ge 2$. Then $D^{[-m+1,0]}(\mathrm{mod}\,\Lambda)$ is indecomposable-finite iff $\Lambda$ is representation-finite and the tree type $\Delta$ of its stable Auslander–Reiten quiver is:
     - $A_1, A_2, A_3, A_4$ for $m = 2$,
     - $A_1, A_2$ for $m \in \{3, 4\}$,
     - $A_1$ for $m \ge 5$.
  2. **Derived Dynkin vs. representation-infinite tensor quivers $R_{n,m} = k\vec{A}_n \otimes_k k\vec{A}_m$ (`Proposition 5.4`, `Corollary 1.2`):** Verified Cartan matrices $C_{n,m} = C_n \otimes C_m$ and symmetric Tits quadratic forms $q(x) = x^T E_{n,m} x$ over $\mathbb Z$: $R_{2,1}, R_{2,2}, R_{2,3}, R_{2,4}$ match Dynkin $A_2, D_4, E_6, E_8$ positive definiteness ($\det(E + E^T)$ and leading principal minors $> 0$), whereas $R_{2,5}$ ($\tilde E_8$-type radical vector) and $R_{3,3}$ ($\tilde E_6$-type radical vector) possess explicit positive isotropic null-vectors $q(v) = 0$.
  3. **Relative Frobenius extended stable categories & upper triangular lifting (`Theorem 1.1`, `Theorem 1.2`, `Proposition 5.1`):** Verified $m \times m$ upper triangular matrix algebra $U_m(\mathrm{End}_{\underline{\mathcal A}}(T))$ multiplication/associativity over exact $\mathbb Z$-matrices and the char-2 nonstandard stable Auslander–Reiten mesh relation $b_1 a_1 + b_2 a_2 + b_3 a_3 = 0$.
- **Artifacts:**
  - Exact Cartan/Tits/matrix-algebra verifier: [verify_extended_stable_categories_selfinjective.py](./verify_extended_stable_categories_selfinjective.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [ExtendedStableCategoriesSelfinjective.lean](./lean/ExtendedStableCategoriesSelfinjective.lean)
