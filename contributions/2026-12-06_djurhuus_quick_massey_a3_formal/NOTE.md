# Cycle #1012 - Djurhuus-Quick (arXiv:2510.17527): Intrinsic A_3-Formality and Vanishing Triple Massey Product in F_2[a,b,c]/(ab,bc)

- **Source:** arXiv:2510.17527 (*Non-realizability of a triple Massey product for the algebra $\mathbb{F}_2[a,b,c]/(ab,bc)$*, Eivind Xu Djurhuus & Gereon Quick).
- **Topic:** Proof that the graded quadratic algebra $A = \mathbb{F}_2[a,b,c]/(ab,bc)$ is Koszul and satisfies $\operatorname{HH}^{3,-1}(A) = 0$, hence every differential graded $\mathbb{F}_2$-algebra with cohomology algebra $A$ is intrinsically $A_3$-formal and has vanishing triple Massey product $\langle a, b, c \rangle$.
- **Key Verified Facts:**
  - Exact construction of the Koszul complex $K'_2, K'_3, K'_4 \subset V^{\otimes n}$ over $\mathbb{F}_2$ (dimensions 5, 8, 13) with distributive element $e = c \otimes a + a \otimes c$.
  - Exact $\mathbb{F}_2$-linear algebra over $\operatorname{Hom}(K'_2, A^1) \xrightarrow{\partial^2} \operatorname{Hom}(K'_3, A^2) \xrightarrow{\partial^3} \operatorname{Hom}(K'_4, A^3)$ confirms $\partial^3 \circ \partial^2 = 0$, $\operatorname{rank}(\partial^2) = 10$, $\operatorname{rank}(\partial^3) = 22$, and $\dim \operatorname{HH}^{3,-1}(A) = 32 - 10 - 22 = 0$.
  - 20 Lean 4 theorems verify Koszul basis dimensions, bar/Koszul Hom rank-nullity identities, and degree shifts in pure constructive `Nat`.
