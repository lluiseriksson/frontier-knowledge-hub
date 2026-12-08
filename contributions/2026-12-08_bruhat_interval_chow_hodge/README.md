# Chow Rings and Hodge Theory of Bruhat Intervals (`arXiv:2612.10756`)

- **Paper:** *Chow rings and Hodge theory of Bruhat intervals* — Yibo Gao, Tao Gui, Shixuan Zeng, Shanwei Zhang (`math.CO`, `math.AG`).
- **Core results verified:**
  1. **Bruhat interval Chow ring & Coxeter Chow Hilbert series (`Theorem 1.2` & `Theorem 1.5`):** For any Coxeter interval $[u,v]$, the equivariant Chow ring $\widetilde{\mathrm{CH}}_{u,v} = A[x_z \mid u < z < v]/\widetilde{\mathcal J}_{u,v}$ (from normalized directed Bruhat-graph path differences $t_{\pi,z} = \overline{\alpha} - \overline{\beta}$) is free of rank $|\mathcal P_{u,v}|$ and its Artinian reduction $\mathrm{CH}_{u,v}$ has Hilbert series equal to the Coxeter Chow polynomial $H_{u,v}(q) = (-\widehat R^{-1})_{u,v}$.
  2. **Combinatorial invariance of KL & Coxeter Chow polynomials (`Corollary 1.6`):** Verified exact Bruhat-graph incidence convolution $\widehat R(q)$, inverse $H_{u,v}(q)$, path-degree sum $\sum_{\pi\in\mathcal P_{u,v}} q^{k_\prec(\pi)}$, and Kazhdan–Lusztig $P_{x,y}(q)$ across symmetric groups $S_3$ and $S_4$, plus the $A_1 \times A_1$ vs $A_2$ diamond comparison ($x_s = x_t$ vs $2 x_s = x_t$).
  3. **Poincaré duality, Hard Lefschetz & Hodge–Riemann signature (`Theorem 1.7`):** Verified palindromicity, unimodality, ample-cone convexity inequalities $(a_z-a_x)/(h_z-h_x) > (a_y-a_z)/(h_y-h_z)$, and quadratic pairing signs.
- **Artifacts:**
  - Exact rational polynomial & Coxeter poset verifier: [verify_bruhat_interval_chow_hodge.py](./verify_bruhat_interval_chow_hodge.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [BruhatIntervalChowHodge.lean](./lean/BruhatIntervalChowHodge.lean)
