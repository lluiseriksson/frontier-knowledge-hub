# Cohomology of Special Unitary Groups & Congruence Subgroups (arXiv:2604.03887)

- **Author:** Claudio Bravo (Universidad de Talca), *Cohomology of special unitary groups and congruence subgroups*, arXiv:2604.03887 (`math.KT`, `math.GR`, `math.NT`).
- **Core Results:**
  1. **Hochschild–Serre Decomposition Over Arbitrary $\mathrm{PGL}_2(F)$-Modules (`Theorem main teo 0`):** Studies the non-isotrivial quasi-split special unitary $\mathbb{P}^1_F$-group scheme $\mathrm{SU}_{3, \mathbb{P}^1_F}$ defined by the hermitian form $h_R(x,y,z) = x\bar{z} + y\bar{y} + z\bar{x}$ over $F[\sqrt{t}]/F[t]$ ($\mathrm{char}(F) \ne 2$). Using the split exact congruence sequence $1 \to \Gamma(t) \to \mathrm{SU}_3(F[t]) \to \mathrm{PGL}_2(F) \to 1$ and the amalgamated decomposition of $\Gamma(t)^{\mathrm{ab}}$, proves for every $\mathrm{PGL}_2(F)$-module $M$ that
     $$H^1\bigl(\mathrm{SU}_3(F[t]), M\bigr) \cong H^1\bigl(\mathrm{PGL}_2(F), M\bigr) \oplus \mathrm{Hom}_{B(F)}\bigl(\sqrt{t}F[\sqrt{t}], M\bigr).$$
  2. **Pure Twisted Homotopy Invariance for Irreducible Representations (`Theorem main teo 1`):** Over any field $F$ with $\operatorname{char}(F) = 0$ and every irreducible representation $V$ of $\mathrm{PGL}_2(F)$, proves $\mathrm{Hom}_{B(F)}(J, V) = 0$ and hence
     $$H^1\bigl(\mathrm{SU}_3(F[t]), V\bigr) \cong H^1\bigl(\mathrm{PGL}_2(F), V\bigr)$$
     with **no** adjoint-representation extra summand (sharply contrasting Knudson's $\mathrm{SL}_n(F[t])$ result where $V = \mathrm{Ad}$ adds $F$ or $F^\infty$).
- **Verification Scope:**
  - Exact zero-float polynomial/quadratic Hermitian $3 \times 3$ matrix verifier (`verify_bravo_su3_cohomology_homotopy_inv.py`) over $R = \mathbb{Q}[s]/(s^2 - d)$ (modeling $\bar{s} = -s$ for $\sqrt{t}$) verifying $\mathrm{SU}_3$ group closure ($M^\dagger H M = H$ and $\det M = 1$ with anti-diagonal metric $H_{i, 2-i} = 1$) for the $K$-split torus $\operatorname{diag}(u, 1, u^{-1})$, maximal $L$-torus $\operatorname{diag}(\lambda, \bar{\lambda}\lambda^{-1}, \bar{\lambda}^{-1})$, and $\mathrm{SL}_3$ unipotent root elements (preserving $h_R$, exact group inverses & congruence kernel reduction $\Gamma(s) \pmod s \to \mathrm{PGL}_2$), alongside $B(F)$-scaling orthogonality.
  - Axiom-free Lean 4.36.0 formalization (`BravoSu3CohomologyHomotopyInv.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
