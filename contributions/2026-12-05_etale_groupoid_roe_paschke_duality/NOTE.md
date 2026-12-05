# Roe Algebras & Coarse Index Maps for Proper Etale Groupoid Actions II (arXiv:2610.29879)

- **Core Results:**
  - **Groupoid Roe Algebras vs Reduced Crossed Products:** Identifies the Roe algebra `C_G^*(L^2(G, E))` with `K(E) x_r G` and `K(E x_r G)` and lifts cutoff functions `c in C_c(Z)` to controlled isometries `V_c : E -> L^2(G, E)` realizing operator averaging `T' = V_c^* tilde(T) V_c` and multiplier projection `tilde(Phi)_E(V_c V_c^*) = pi_{x_r G}(p_c)`.
  - **Paschke-Higson Square & Baum-Connes Comparison (`thm:main PH square`, `thm:main compare`):** Constructs a commuting square connecting `K_{*+1}(D_G^*/C_G^*)` via boundary `partial_{*+1}` and Paschke-Higson `PH_{*+1}` to `KK_*^G(C_0(Z), A)` and the Baum-Connes assembly map `mu_{G, A}` via coarse `KC_*(Z; G, A)`, without needing a metric on `Z`, plus coarse invariance under groupoid Rips complex inclusion `|Delta^0| -> |Delta|`.
- **Verification:** `verify_etale_groupoid_roe_paschke_duality.py` + `EtaleGroupoidRoePaschkeDuality.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
