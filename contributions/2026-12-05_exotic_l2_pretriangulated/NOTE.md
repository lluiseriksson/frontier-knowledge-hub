# arXiv:2608.15203 — An Exotic Finite Pretriangulated Category Over Any Algebraically Closed Field

- **Authors:** Javier Díaz Cabrera, Fernando Muro (Universidad de Sevilla)
- **Domain:** `math.KT` / `math.RT` / `math.CT` (Triangulated Categories & Preprojective Algebras)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Result
Proves that over **any algebraically closed field $k$ of arbitrary characteristic**, the category $\mathrm{proj}(P(\mathbb{L}_2))$ of finite-dimensional projective right modules over the $10$-dimensional preprojective algebra $P(\mathbb{L}_2)$ of generalized Dynkin type $\mathbb{L}_2$ ($a_1 a_2 = b^2$, $a_2 a_1 = 0$) admits a **pretriangulated structure that is neither an algebraic nor a topological triangulated category structure**:
- **Inverse shift functor (`Eq. eq:sigma_automorphism`):** Induced by restricting scalars along $\sigma \in \mathrm{Aut}(P(\mathbb{L}_2))$ with $\sigma(e_i) = e_i$, $\sigma(a_i) = -a_i$, $\sigma(b) = -b - b^3$.
- **Obstruction method:** Refines the Hanihara–Muro twisted $3$-periodic criterion (`Theorem thm:Hanihara-Muro`) and lifts the $\mathbb{Z}$-free form $P(\mathbb{L}_2)^{\mathbb{Z}}$ to rule out both algebraic (dg/Frobenius) and topological (stable model category) enhancements.
