# arXiv:2608.17706 — A Symmetric Counterexample to the Snashall-Solberg Conjecture

- **Authors:** Kai Wang, Guodong Zhou
- **Domain:** `math.KT` / `math.RA` / `math.RT` (Hochschild Cohomology & Selfinjective Algebras)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Result
Proves that the trivial extension $T(A) = A \oplus D(A)$ of the $7$-dimensional Xu–Snashall algebra $A = KQ/\langle a^2, b^2, ab-ba, ac\rangle$ gives the **first known symmetric (hence selfinjective) counterexample** to the Snashall–Solberg conjecture across arbitrary field characteristics:
- **Hochschild quotient surjection (`Theorem Theorem: surjection of Hochschild cohomology`):** Since $p: T(A)\to A$ and $\iota: A\to T(A)$ obey $p\circ\iota = \mathrm{id}_A$, $\varphi^*: \mathrm{HH}^*(T(A)) \twoheadrightarrow \mathrm{HH}^*(A)$ is a surjective graded algebra homomorphism sending nilpotents to nilpotents, inducing $\overline{\varphi^*}: \mathrm{HH}^*(T(A))/\mathcal{N} \twoheadrightarrow \mathrm{HH}^*(A)/\mathcal{N}$.
- **Non-finite generation:** Because $\mathrm{HH}^*(A)/\mathcal{N} \cong K\oplus K[x,y]y$ ($\mathrm{char}\,K=2$) or $K\oplus K[x^2,y^2]y^2$ ($\mathrm{char}\,K\neq 2$) is not finitely generated, neither is $\mathrm{HH}^*(T(A))/\mathcal{N}$.
