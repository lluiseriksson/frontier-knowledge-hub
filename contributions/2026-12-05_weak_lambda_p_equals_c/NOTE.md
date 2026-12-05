# Weak $\lambda$-Set That Is Not a $\lambda$-Set Under $\mathfrak{p}=\mathfrak{c}$ (arXiv:2611.06312)

- **Paper:** *A Weak $\lambda$-Set That Is Not a $\lambda$-Set under $\mathfrak{p} = \mathfrak{c}$* (Alexander V. Osipov, Anton E. Lipin)
- **Source inspected:** `weak_lambda_p_equals_c_article_1_.tex` (`1-736`, full)
- **Domain:** Set-theoretic topology, cardinal invariants ($\mathfrak{p}, \mathfrak{b}, \mathfrak{t}, \mathfrak{c}$), Hindman combinatorics

## Core Mathematical & Algorithmic Takeaways

1. **Resolution of Rodrigues–Ronchim–Szeptycki Question 4.6 (`Theorem thm:main`, `Corollary cor:MA`):**
   - Assuming $\mathfrak{p} = \mathfrak{c}$ (hence $\mathrm{MA}(\sigma\text{-centered})$ and compatible with $\neg\mathrm{CH}$), Cantor space $2^\omega$ (and $\mathbb{R}$ via middle-thirds embedding) contains a weak $\lambda$-set $X = \mathrm{Fin} \cup S$ that is not a $\lambda$-set.
   - Disjoint countable subsets $A_0, A_1 \subseteq X$ split via a complementary relative $F_\sigma$ (hence $\Delta^0_2$) partition $P_i = (X \cap H_{\alpha, i}) \cup E_{\alpha, i}$, whereas $\mathrm{Fin}$ fails to be relative $G_\delta$ in $X$ because $\{e_x : x \in S\}$ is $\le^*$-unbounded (`Lemma lem:finite-test`).
2. **Finite-Unions Hindman Separation (`Section 4`, `Lemma lem:sep`):**
   - Iteratively thinning by Hindman's finite-unions theorem on block tails produces $B = (b_k)_{k<\omega} \preceq C$ where every tail coloring $c(t \cup u) = \varepsilon_{k,t}$ stabilizes for $t \subseteq [0, \max b_k]$ and $u \in \mathrm{FU}((b_n)_{n>k})$.
   - Covering $D(B)$ by compact Cantor copies $L_{k,t,j}$ and disjointifying via $E_m = L_m \setminus \bigcup_{\ell < m} L_\ell$ extends any $2$-coloring of $\mathrm{Fin}$ to $D(B) = H_0 \sqcup H_1$ with relative $F_\sigma$ classes.
3. **Block Condensation Chains & Sparse Domination Escape (`Lemmas lem:pdiag`, `lem:sparse`, `lem:strict`, `lem:initial`):**
   - Even/odd block splitting $C^{\mathrm{ev}} = (d_{2n})_{n<\omega}$ leaves $|x_\beta \setminus \supp(C^{\mathrm{ev}})| = \aleph_0$, forcing strict enumeration increase $e_{x_\beta} <^* e_{x_\alpha}$ via finite counting gaps $|B \cap [0,m]| - |A \cap [0,m]| \ge 2 \implies e_B(n) < e_A(n)$.
   - Picking $\min b_{k_n} > g(m_n)$ at cumulative block offset $m_n = \sum_{j<n} |b_{k_j}|$ forces $e_x(m_n) > g(m_n)$ infinitely often.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float finite models of strictly separated block sequences, symmetric-difference hulls $s \mathbin{\triangle} \bigcup b_n$, counting-gap inversion $e_B(n) < e_A(n)$, cumulative block offsets $m_n$, and disjointified cover indices.
