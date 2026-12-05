# Higher Kazhdan Projections for One-Relator Groups (arXiv:2609.00493)

- **Authors:** Sanaz Pooya (Universität Potsdam), Baiying Ren, Hang Wang (ECNU Shanghai)
- **Core Results:**
  - **Baum-Connes Combinatorial Euler Formula (`Theorem main thm1`):** Identifies the Baum-Connes image of Emerson-Meyer's combinatorial equivariant Euler class with higher Kazhdan projections: `(-1)^n [p_n] = mu^G([Eul^{cmb}]) = sum_{sigma in G \ SX} (-1)^{|sigma|} [rho_sigma] in K_0(C^*_r(G))`.
  - **First Kazhdan Class of One-Relator Groups (`Theorem theorem: one relator groups`):** For any finitely generated infinite one-relator group `G = <X | r>` whose first Laplacian `Delta_1` has a spectral gap at zero, proves `[p_1] = (|X| - 1)[1] - [e]`, where `e` is the averaging projection of the finite cyclic torsion subgroup determined by the proper-power decomposition of `r`.
  - **Virtually Free & Hyperbolic Delocalized `\ell^2`-Betti Numbers:** Recovers `beta^{(2)}_1(SL(2, Z)) = 1/12` via `Z_4 *_{Z_2} Z_6`, `2g - 2` for closed genus-`g` surfaces, and explicit formulas for `tau_{<g>}([p_1])` when `G` is hyperbolic.
- **Verification:** `verify_higher_kazhdan_one_relator.py` + `HigherKazhdanOneRelator.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).