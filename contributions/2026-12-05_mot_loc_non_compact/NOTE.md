# arXiv:2608.10681 — $\mathrm{Mot}^{\mathrm{loc}}$ is Not Compactly Generated

- **Author:** Maxime Ramzi
- **Domain:** `math.KT` / `math.AT` / `math.CT` (Noncommutative Motives & Localizing Invariants)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Result
Proves that for **any connective $\mathbb{E}_2$-ring spectrum $R$ with $R_{\mathbb{Q}} \neq 0$** (in particular for the sphere spectrum $R = \mathbb{S}$), the $\infty$-category $\mathrm{Mot}_R^{\mathrm{loc}}$ of Blumberg–Gepner–Tabuada localizing motives is **not compactly generated**, settling the absolute question after Efimov's relative counterexample $\mathrm{Mot}_{\mathbb{Q}[x]}^{\mathrm{loc}}$:
- **Proof mechanism:** Uses Efimov rigidity (`Theorem thm:rigidity`: compact = dualizable, filtered colimits preserve $(\mathrm{Mot}_-)^{\mathrm{dbl}}$) combined with Mathew's theorem (`Theorem thm:Akhil`: $\mathrm{HH}(M/A)$ has trivial $S^1$-action for dualizable motives over connective rational $\mathbb{E}_\infty$-rings). Because $\mathrm{HH}(S/R)$ for the split square-zero extension $S = R \oplus \Sigma R$ contains $R[S^1]$ as a retract summand, its motive cannot lie in $\mathrm{Ind}((\mathrm{Mot}_R)^\omega)$.
