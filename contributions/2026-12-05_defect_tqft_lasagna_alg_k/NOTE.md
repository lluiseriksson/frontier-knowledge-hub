# Defect TQFTs, Generalized Cobordism Hypothesis, and Algebraic K-Theory (arXiv:2610.41105)

- **Author:** Keyao Peng
- **Core Results:**
  - **Generalized Cobordism Hypothesis & Lasagna Pontryagin-Thom (`thm:gPT`):** For additive Picard `∞`-groupoids, constructs framed defect bordism categories `Lasa_n^{C, x}` from opetopic Poincaré-dual local branes (`PD(K_{>= m})`) and proves `K(C) ~ sp |Lasa_n^{C^~, x}|`, yielding `PT_d : Xi_d^{Vect_F, oplus} -> K_d(F)` for `d < n`.
  - **Low-Dimensional `K`-Theory Geometry (`sec:examples`):** `K_0(F) = Z` via signed dimension of branched local systems; `K_1(F) = F^x` via normalized circle monodromy `L_r(g) -> det(g)` with Hopf framing identity `[S^1, tau_1; F^r] = L_{2r}(swap) = L_r(-I_r)` (`det = (-1)^{r^2} = (-1)^r`); and `K_2(F)` commuting Steinberg relation fillings `[E_{12}(x), E_{23}(y)] = E_{13}(xy)`.
- **Verification:** `verify_defect_tqft_lasagna_alg_k.py` + `DefectTqftLasagnaAlgK.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
