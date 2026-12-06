# Transfers on $\mathbb{A}^1$-Connected Components of Quasi-Split Groups and the Norm Principle (Hogadi–Sawant, `arXiv:2512.15324`)

- **Cycle:** `953` (**18,000 Theorem Grand Milestone**)
- **Date:** `2026-12-06`
- **Paper:** *Transfers on $\mathbb{A}^1$-connected components of quasi-split groups and the norm principle* (`transfers.tex`)
- **Authors:** Amit Hogadi, Anand Sawant
- **ArXiv:** `2512.15324` (`math.AG`, `math.AT`, `math.GR`)
- **Primary Lemma:** `hogadi_sawant_a1_transfers_norm_principle`
- **Verification:** `OVH Python (verify_hogadi_sawant_a1_transfers_norm_principle.py, -W error) + Lean 4.36.0 (HogadiSawantA1TransfersNormPrinciple.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Strict $\mathbb{A}^1$-Invariance & Voevodsky Transfers (`theorem intro main`):**
   If $G$ is a quasi-split reductive (or connected semi-simple/isotropically quasi-split) algebraic group over a perfect field $k$, then its sheaf of $\mathbb{A}^1$-connected components $\pi_0^{\mathbb{A}^1}(G)$ admits canonical Voevodsky transfers and is therefore a strictly $\mathbb{A}^1$-invariant sheaf with transfers over $k$.
2. **Full Merkurjev Norm Principle for Quasi-Split Groups (`corollary intro main`):**
   For any quasi-split group $G$ over $k$ and any homomorphism $\phi \colon G \to H$ into a torus $H$, the norm principle holds for $G$ with respect to $\phi$: for every finite field extension $L/F$ over $k$, $N_{L/F}(\phi(G(L))) \subseteq \phi(G(F))$. This removes prior Barquero–Merkurjev type restrictions ($D_{n \ge 4}$, $E_6$, $E_7$).
3. **Norm Principle on $\pi_0^{\mathbb{A}^1}(G)$ & Rost Nilpotence / Rost–Serre Transfers:**
   Transfer structures on Nisnevich sheaves of $\mathbb{A}^1$-connected components factor norm maps through finite correspondences $[L : F]$ in $\mathrm{DM}^{\mathrm{eff}}_-(k)$, forcing homotopy-invariant norm functoriality across arbitrary reductive types.
