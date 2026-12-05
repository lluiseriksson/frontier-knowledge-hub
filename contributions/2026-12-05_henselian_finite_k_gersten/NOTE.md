# arXiv:2608.18789 — Finite-Coefficient $K$-Theory of Henselian Valued Fields and Gersten Injectivity

- **Author:** Niels Feld
- **Domain:** `math.KT` / `math.AG` / `math.AC`
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Value-exterior splitting (`Theorem thm:intro-value-exterior-splitting`):** For a henselian valuation ring $W$ with fraction field $L$, residue field $k$, value group $\Gamma_W$, and prime power $N = \ell^\nu \in W^\times$, choosing a $\mathbb{Z}/N$-basis $B$ of $\Gamma_W / N\Gamma_W$ gives an equivalence of complete filtered spectra
  $$\bigoplus_{J \subseteq B\text{ finite}} \Sigma^{|J|} \mathrm{Fil}_{\mathrm{mot}}^{\bullet - |J|} K(k; \mathbb{Z}/N) \xrightarrow{\simeq} \mathrm{Fil}_{\mathrm{mot}}^\bullet K(L; \mathbb{Z}/N),$$
  whose $J = \varnothing$ summand is the specialization map, yielding split Gersten injectivity $K_n(W;\mathbb{Z}/N) \hookrightarrow K_n(L;\mathbb{Z}/N)$.
- **Prüfer-base & regular henselian-pair Gersten injectivity:** Extends split injectivity via Moore-spectrum primary decomposition to arbitrary invertible $N$, henselian local ind-smooth algebras over Prüfer rings, and regular henselian pairs $(R, \mathfrak{p})$.
