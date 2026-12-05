# arXiv:2608.09426 — On the Circle-Equivariant Cellular Tate Filtration

- **Authors:** Toni Annala, Piotr Pstrągowski
- **Domain:** `math.AT` / `math.KT` (Chromatic Homotopy, Filtered Spectra & Cyclic Homology)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Optimal $\mathbf{E}_2$-lax monoidality (`Theorem theorem:introduction_bt_tate_filtration_is_lax_e2_monoidal`):** Formalizes Jacob Lurie's argument that the cellular Tate filtration $F_T^\ast({-}^{tS^1}): \mathbf{Sp}^{BS^1} \to \mathrm{Fil}(\mathbf{Sp})$ is $\mathbf{E}_2$-lax monoidal (and cannot be $\mathbf{E}_3$-monoidal even over $\mathbb{Z}$).
- **Décalage–doubling comparison (`Theorem theorem:introduction_comparison_of_bt_tate_and_standard_tate`):** Establishes $\mathrm{Dec}(\mathrm{Dec}(d_! X)) \simeq d_!\mathrm{Dec}(X)$, showing $\mathrm{Dec}(d_! F_T^\ast(X^{tS^1})) \simeq (\tau_{\ge \ast}X)^{tS^1}$ and $d_!\mathrm{Dec}(F_T^\ast(X^{tS^1})) \simeq \mathrm{Dec}((\tau_{\ge \ast}X)^{tS^1})$.
- **Equivalence of all three HKR filtrations (`Theorem theorem:introduction_hkr_comparison`):** Uses synthetic cellular Tate filtration to prove $F^\ast_{\mathrm{Ant}} F_T^\ast \mathrm{HP}(A/k) \simeq F^\ast_{\mathrm{BL}} F_T^\ast \mathrm{HP}(A/k) \simeq F_T^\ast F^\ast_{\mathrm{Rak}} \mathrm{HP}(A/k)$ on $\mathrm{HP}$ and $\mathrm{HC}^-$.
