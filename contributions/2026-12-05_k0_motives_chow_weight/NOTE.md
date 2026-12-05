# arXiv:2608.15235 — $K_0$-Motives and the Chow Weight-Heart

- **Authors:** Fangzhou Jin, Kunpeng Li (Tongji University)
- **Domain:** `math.KT` / `math.AG` (Motivic Algebraic $K$-Theory & Weight Structures)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Chow weight-heart equivalence (`Theorem thm:main`):** For a scheme $S$ admitting a dominant finite-type morphism $S \to B$ to an integral separated scheme $B$ of dimension $\le 3$, letting $\mathcal{P}$ be the set of non-invertible primes on $S$, proves
  $$\mathbf{KM}(S)[\mathcal{P}^{-1}] \simeq \mathrm{Ho}\bigl(\mathbf{DK}_c^{w=0}(S)[\mathcal{P}^{-1}]\bigr),$$
  identifying Gillet–Soulé's $K_0$-motives with the heart of Bondarko–Luzgarev's Chow weight structure on compact $\mathbf{KGL}_S$-modules, valid in mixed characteristic.
- **Method:** Develops Borel–Moore $K$-motives in $\mathbf{DK}$ (matching $G$-theory over regular bases) and explicit $\mathrm{Tor}$-product intersection formulas in $G_0$ (bounded by Lemma `lm:Tortens`).
