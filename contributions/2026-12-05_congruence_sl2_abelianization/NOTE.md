# arXiv:2608.17763 — Abelianization of Congruence Subgroups of $\mathrm{SL}_2$ over $S$-Integers

- **Authors:** Pedro H. Amorim, Isadora V. Picinini, Bruno R. Ramos, Thiago Verissimo
- **Domain:** `math.KT` / `math.NT` / `math.GR`
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Local linearization (`Theorem H1(Gammaloc)`):** For a local ring $A$ with $\mathrm{char}(A/\mathfrak{m}_A) \neq 2$, $\Gamma(A,\mathfrak{m}_A)^{\mathrm{ab}} \simeq \mathfrak{sl}_2(\mathfrak{m}_A/\mathfrak{m}_A^2) = \mathfrak{n}^- \oplus \mathfrak{h} \oplus \mathfrak{n}^+$.
- **Global $S$-integer abelianizations (`Theorems H1(GammaGlob1)`, `Gg_1Glob1`, `Gg_0Glob`):** For a Dedekind domain $A = \mathcal{O}_{K,S}$ not totally imaginary with $|S| \ge 2$ and $\mathfrak{p} \neq 0$:
  - $H_1(\Gamma(A,\mathfrak{p}),\mathbb{Z}) \simeq \kappa(\mathfrak{p})^3 \oplus H_1(\mathrm{SL}_2(A),\mathbb{Z})$ ($|\kappa(\mathfrak{p})| \ge 4$, odd char) and $\kappa(\mathfrak{p})^2 \oplus H_1(\mathrm{SL}_2(A),\mathbb{Z})$ ($|\kappa(\mathfrak{p})|=3$).
  - $H_1(\Gamma_1(A,\mathfrak{p}),\mathbb{Z}) \simeq \kappa(\mathfrak{p}) \oplus H_1(\mathrm{SL}_2(A),\mathbb{Z})$ ($|\kappa(\mathfrak{p})| \ge 3$).
  - $H_1(\Gamma_0(A,\mathfrak{p}),\mathbb{Z}) \simeq \kappa(\mathfrak{p})^\times \oplus H_1(\mathrm{SL}_2(A),\mathbb{Z})$ (or with an extra $\kappa(\mathfrak{p})$ summand at $|\kappa(\mathfrak{p})|=3$).
- **Second cohomology torsion (`Proposition torsion-prp`):** $H^2(\hat{\Gamma}(A,\mathfrak{p}), \mathbb{Z})_{\mathrm{tor}} \simeq H_1(\hat{\Gamma}(A,\mathfrak{p}), \mathbb{Z})_{\mathrm{tor}}$.
