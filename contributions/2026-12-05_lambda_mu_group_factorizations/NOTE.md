# Computational $(\lambda, \mu)$-Fold Factorizations of Finite Abelian Groups (`arXiv:2611.35385`)

- **Paper:** Donald L. Kreher (Michigan Tech), Shuxing Li (University of Delaware), and Douglas R. Stinson (University of Waterloo), *A computational approach to $(\lambda,\mu)$-fold factorizations of groups* (`arXiv:2611.35385`).
- **Core Algebraic & Classification Results Formalized:**
  1. **Group-Ring Factorization Identity & Mate Uniqueness (`eqn-counting`, `thm-matrixrep`, `thm-unique`, `thm-unique2`):**
     Subset pair $(S, T)$ in a group $G$ of order $n$ is a $(\lambda,\mu)$-fold factorization $\mathsf{F}(G, s, t, \lambda, \mu)$ iff $M(S)M(T) = \lambda(J - I) + \mu I$, forcing $st = \lambda(n-1) + \mu$ and determinant $(\mu-\lambda)^{n-1}(\lambda n + \mu - \lambda) = (\mu-\lambda)^{n-1} st \ne 0$ for $\lambda \ne \mu$. Consequently each factor uniquely determines its mate and complement $(G \setminus S, T)$ shifts parameters to $(n-s, t, t-\lambda, t-\mu)$ (`lem-complement`).
  2. **Orderly Canonicity & Hillar–Rhea Abelian Automorphism Size (`def-canonical-factorization`, `prop-canonical`, `autsize.lem`):**
     Under affine/automorphic equivalence $(S', T') = (f(S)g, f(T)g^{-1})$ (plus swap when $s=t$), every equivalence class contains a unique canonical representative (illustrated by normalizing $F[\mathbb{Z}_{21}, 8, 8, 3, 4]$ via $x \mapsto 2x+7 \bmod 21$). Exact $|\mathrm{Aut}(G_p)| = \prod_k (p^{r+1-d_k} - p^{r-k}) \prod_j (p^{m_j})^{d_j-1} \prod_i (p^{m_i-1})^{c_i}$ yields e.g. $|\mathrm{Aut}(\mathbb{Z}_8 \times \mathbb{Z}_2^2)| = 384$.
  3. **Exact Classification Witnesses Through Order $n \le 34$ (`sec-computation`, Table `Exists`):**
     Independently checks explicit explicit computer-discovered factorizations up to $n = 34$, including cyclic cases ($n = 15, 19, 21, 23, 25, 29, 31, 33, 34$) and noncyclic 2-group realizations ($n = 32$ in $\mathbb{Z}_{16} \times \mathbb{Z}_2$, $\mathbb{Z}_8 \times \mathbb{Z}_4$, $\mathbb{Z}_8 \times \mathbb{Z}_2^2$).
- **Artifacts:**
  - Exact group-ring/matrix/automorphism verifier: `verify_lambda_mu_group_factorizations.py`
  - Zero-axiom Lean 4 formalization: `LambdaMuGroupFactorizations.lean`
