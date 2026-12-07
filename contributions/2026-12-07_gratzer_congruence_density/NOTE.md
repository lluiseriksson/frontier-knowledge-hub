# A sharp bound on congruence density in finite lattice extensions (arXiv:2612.07944)

- **Author:** George Grätzer (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_gratzer_congruence_density.py](verify_gratzer_congruence_density.py) — `56/56` exact finite-lattice congruence and rational `Fraction` density checks pass (`CERT_SHA256=60884c1a08b52aa27286b0fb59362e11c94edcb0ace45fe167005f9f200033ed`).
  - Enumerates complete congruence lattices $\operatorname{Con}(L)$ by principal closure for chains $C_1..C_6$, square $B_2$, diamond $M_3$, pentagon $N_5$, and glued sums $A \dot{+} B$, proving Grätzer's Main Theorem $\operatorname{cd}(L) \le 2^{-\max(\Delta_j, \Delta_m)}\operatorname{cd}(S)$ across $11$ sublattice extension pairs and exact glued multiplicativity `eq:glued-sum`.
  - Verifies the sharpness family `cor:sharpness` for $k=1,2,3$ ($|S|=2k+1$, $|L|=3k+1$, $|\operatorname{Con}(S)|=|\operatorname{Con}(L)|=4^k$, $\Delta_j=\Delta_m=k$, $\operatorname{cd}(S)=1$, $\operatorname{cd}(L)=2^{-k}$).
- **Lean 4.36.0 kernel:** [GratzerCongruenceDensity.lean](lean/GratzerCongruenceDensity.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
