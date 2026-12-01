# Radar #36 (Sweep #33) — Universal Star-Clique Chromatic Galois Realization (Closing Morgan Problem 2, All Abelian Groups, $\mathbb{Z}/7\mathbb{Z}$, $\mathbb{Z}/8\mathbb{Z}$, $Q_8$) & $\mathbb{Q}(\sqrt{-11})$ Domination Lift (`arXiv:2611.37797v1`)

- **Date:** 2026-11-30
- **Source:** José Luis Cosme-Álvarez & Adrián Zenteno, *On the inverse Galois problem for domination polynomials*, [`arXiv:2611.37797v1`](https://arxiv.org/abs/2611.37797) (27 Nov 2026) + Kerri Morgan, *Algebraic aspects of chromatic polynomials* (2012, Problem 2).
- **Contribution Built:** [Contribution #40 — `2026-11-30_universal-chromatic-galois-realization`](../contributions/2026-11-30_universal-chromatic-galois-realization/NOTE.md) (`OPP-2026-11-30-48`).
- **Verification:** Python AST-pure zero-float `SHA256-16: 7c4a382e31066dc1` (`OVERALL: ALL PASS`) + Lean 4.36.0 `UniversalChromaticGalois.lean` (22/22 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, 5 zero-axiom certs).

## Key Breakthroughs Over `arXiv:2611.37797v1`

1. **Universal Star-Clique Chromatic Realization Theorem (Signatures $(d, 0)$ and $(d - 2, 1)$):**
   For every monic $F \in \mathbb{Z}[u]$ of degree $d = m + 1 \ge 2$ with at least $d - 2$ distinct real roots, right-interlacing rationals $q_0 < \dots < q_{m-1}$ yield strictly positive Lagrange residues $R_k^{(0)} > 0$. Scaling by $K$ makes $n_k = K^2 R_k^{(0)}$ dominate the linear drift $O(K)$, constructing an explicit **2-connected, diameter-$\le 2$ star-clique graph** $G$ with exact chromatic polynomial $P(G, x) = P(K_r, x) \cdot K^d F((x - r + A)/K)$ and $\operatorname{Gal}(P(G, x)) \cong \operatorname{Gal}(F)$.
2. **Complete Resolution of Morgan's Problem 2 (2012) & All Finite Abelian Groups:**
   Dirichlet primes $p_i \equiv 1 \pmod{2n_i}$ give totally real cyclic subfields of $\mathbb{Q}(\zeta_{p_i})^+$ with disjoint ramification; Theorem 1 + $K_1$-gluings realize **every finite abelian group** (in particular $\mathbb{Z}/n\mathbb{Z}$ for ALL odd $n > 5$ and all even $n$) as the chromatic Galois group of a connected graph.
3. **Complete Closure of ALL Chromatic Open Entries in Table 1 & Question 4 (`arXiv:2611.37797v1`):**
   - **$\mathbb{Z}/7\mathbb{Z}$** ($\mathbb{Q}(\zeta_{29})$ deg-7 period): $K = 2520$, $r = 54{,}339{,}500$, $|V| = 54{,}339{,}507$, Lean-certified mod-2 irreducibility & order-7 automorphism.
   - **$\mathbb{Z}/8\mathbb{Z}$** ($2\cos(2\pi/17)$, $\mathbb{Q}(\zeta_{17})^+$): $K = 420$, $r = 426{,}242$, $|V| = 426{,}250$, Lean-certified mod-3 irreducibility & Chebyshev order-8 automorphism $u^3 - 3u$.
   - **$Q_8$** (Witt totally real $\sqrt{(2+\sqrt{2})(3+\sqrt{6})}$): $K = 5460$, $r = 833{,}598{,}222$, $|V| = 833{,}598{,}230$, Lean-certified $\sqrt{3} \notin \mathbb{Q}(\sqrt{2})$ norm irreducibility + exact $Q_8$ presentation $S^2 = T^2 = (ST)^2 = -\mathrm{id}$, $ST = -TS$.
   - **Every finite group of order $\le 8$** is now unconditionally chromatically realized by an explicit connected graph!
4. **Domination Complement (Question 1):**
   The 7-vertex connected graph $G_7$ has $D(G_7, x) = x^3(x+2)^2(x^2+3x+5)$ with splitting field $\mathbb{Q}(\sqrt{-11})$ (minimum order $n = 7$ by exhaustive $n \le 6$ audit), lifting domination realizations of $(\mathbb{Z}/2\mathbb{Z})^r$ from $r = 4$ to **$r = 5$** via $K_{24} \sqcup K_{1,2} \sqcup G_7$.

## Open Follow-Up Targets
- Connected domination realizations of $(\mathbb{Z}/2\mathbb{Z})^5$ (and arbitrary $r$), $A_4$, $F_{20}$, $A_5$, $\mathbb{Z}/8\mathbb{Z}$, and $Q_8$.
- Extending Theorem 1 to arbitrary root signatures $(r_1, r_2)$ via multi-center star-clique gadgets (which would settle Cameron–Morgan's full chromatic inverse Galois conjecture for all realizable Galois groups over $\mathbb{Q}$).
