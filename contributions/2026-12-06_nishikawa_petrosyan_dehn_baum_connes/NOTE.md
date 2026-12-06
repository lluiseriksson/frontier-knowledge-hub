# Dehn Fillings, Cohen-Lyndon Excision, and Baum-Connes with Finite Wreath Products

- **arXiv:** [2509.15070](https://arxiv.org/abs/2509.15070)
- **Authors:** Shintaro Nishikawa, Nansen Petrosyan
- **Domain:** Operator Algebras, Geometric Group Theory & Equivariant K-Homology
- **Theorem Target (`#1045`):** Theorems `intro_thm_CLP_diagram`, `intro_thm. BCC permanence`, `intro_thm_hyp_BCC_wr`, and `intro_thm_gamma_wr` (*Dehn fillings, equivariant homology, and the Baum-Connes conjecture*)

## Core Results Captured

1. **Proper Classifying Space Excision for Cohen-Lyndon Triples (Theorem `intro_thm_CLP_diagram`):**
   Extends Petrosyan-Sun's Dehn filling space to classifying spaces for proper actions `\underline{E}\bar{G}` whenever `(G, H, N)` is a Cohen-Lyndon triple satisfying finite-subgroup rigidity **(FIN)**, yielding an exact Mayer-Vietoris / excision ladder relating `h_*^H(EH) -> h_*^G(EG)` with `h_*^{\bar{H}}(\underline{E}\bar{H}) -> h_*^{\bar{G}}(\underline{E}\bar{G})` across algebraic `K`, `KH`, `L^{-\infty}`, and Kasparov analytic `K`-homology (`thm_CLP_diagram_Khom`), and computing `K_*(C_r^*(\bar{G}))` for small-cancellation `C(7)` and `C'(1/4)-T(4)` groups.
2. **Meyer-Nest Gamma Elements & Finite Wreath Length Metric (Theorems `intro_thm_gamma_wr`, `intro_thm_hyp_BCC_wr`):**
   If a locally compact second-countable group `G` admits a Meyer-Nest gamma element `\gamma_G = 1_G \in KK_{G,\ell}(C, C)` (especially under linear-controlled finite asymptotic dimension), then every finite-set wreath product `G \wr_\Omega F` inherits `\gamma_{G \wr_\Omega F} = 1` with respect to the additive length `\tilde{\ell}((g_\omega), f) = \sum_{\omega \in \Omega} \ell(g_\omega)`. Combining with Lafforgue proves the **Baum-Connes Conjecture with Coefficients and Finite Wreath Products (BCC-wr)** for ALL hyperbolic groups.
3. **Relatively Hyperbolic Permanence & Lattice Applications (Theorem `intro_thm. BCC permanence`):**
   BCC with finite wreath products passes to relatively hyperbolic groups with residually finite BCC-wr peripherals, establishing BCC-wr for all lattices in real rank-1 simple Lie groups, closed Anderson Einstein Dehn fillings, and finite-index/Dehn-twist quotients `MCG(\Sigma_2) / DT_K`.

## Verification Artifacts

- `verify_nishikawa_petrosyan_dehn_baum_connes.py`: Zero-float stdlib Python check verifying (1) additive wreath product length metric `\tilde{\ell}(g) = \sum_{\omega \in \Omega} \ell(g_\omega)` axioms (triangle inequality, symmetry, `F`-conjugation isometry, and linear-control scaling) on finite wreath groups `(C_m x C_m) \wr_\Omega S_k` and dihedral groups `D_n \wr_\Omega C_k`, and (2) exact Cohen-Lyndon pushout Euler conservation `\chi(\bar{G}) = \chi(G) - \chi(H) + \chi(\bar{H})` & small-cancellation `C(7)` presentations.
- `NishikawaPetrosyanDehnBaumConnes.lean`: Lean 4.36.0 formalization of 20 wreath-length subadditivity, finite-orbit conjugation invariance, and Cohen-Lyndon excision rank identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
