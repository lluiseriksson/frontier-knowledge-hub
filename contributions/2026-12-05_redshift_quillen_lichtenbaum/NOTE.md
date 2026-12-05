# The Redshift Bound from Quillen-Lichtenbaum (arXiv:2608.02180)

- **Author:** Shay Ben-Moshe, *The Redshift Bound from Quillen--Lichtenbaum*, arXiv:2608.02180 (`math.KT`, `math.AT`).
- **Core Results:**
  1. **Chromatic Redshift Upper Bound (`Theorem A / main-thm-intro`):** For any $L_n^f$-local small stable $\infty$-category $\mathcal{C} \in \mathrm{Cat}_{\mathrm{perf}}$, its algebraic $K$-theory satisfies $L_{T(m)} K(\mathcal{C}) = 0$ for all $m \ge n + 2$, reproving the Clausen–Mathew–Naumann–Noel redshift bound by induction on chromatic height $n$ (with $n = 0$ recovering Mitchell's theorem).
  2. **Lubins–Tate Descent from Quillen–Lichtenbaum (`Proposition QL-En` & `Theorem BCL`):** Uses Hahn–Wilson's bounded-above fiber for $K(\mathrm{BP}\langle n\rangle)_{(p)} \to L_{n+1}^f K(\mathrm{BP}\langle n\rangle)$ and an $\mathbb{E}_3$-map $\mathrm{BP}\langle n\rangle \to E$ to show $L_{T(m)} K(E_n) = 0$ for $m \ge n+2$, then lifts via Burklund–Clausen–Levy's $L_{T(n)} \operatorname{colim}_{R/S_{T(n)}} R \simeq E_n$.
  3. **Telescopic Fracture Pullback (`Proposition fracture`):** Shows $K(L_n^f R) \simeq K(L_{T(n)} R) \times_{K(L_{n-1}^f L_{T(n)} R)} K(L_{n-1}^f R)$ for any ring spectrum $R$, yielding $L_{T(m)} K(L_n^f R) \simeq L_{T(m)} K(L_{T(n)} R)$ for all $m \ge n + 2$, enabling finite Galois descent down to $S_{T(n)}$, $L_n^f\mathbb{S}$, and all $L_n^f$-local categories $\mathcal{C}$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_redshift_quillen_lichtenbaum.py`) checking chromatic height bounds $m \ge n + 2$ across Mitchell ($n = 0$) and higher heights, telescopic fracture pullback Euler identities, smashing localization $L_{n-1}^f \mathbb{S} \otimes L_{T(n)} R \simeq L_{n-1}^f L_{T(n)} R$, and filtered-colimit Galois unit vanishing.
  - Axiom-free Lean 4.36.0 formalization (`RedshiftQuillenLichtenbaum.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
