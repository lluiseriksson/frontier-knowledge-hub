# Kontsevich Graph Complex & `GL(n, Z)` Homology via Sharbly Hopf Algebras (arXiv:2610.12263)

- **Authors:** Peter Patzt (University of Oklahoma), Thomas Willwacher (ETH Zürich)
- **Core Results:**
  - **Sharbly dg Hopf Morphism (`Theorem thm:main 1`):** Constructs an explicit morphism of dg Hopf algebras `Phi : U^c G_0^+ -> B = oplus_n Sh(Z^n)_{GL(n, Z)}` sending a graph to its loop-edge adjacency matrix viewed as a sharbly, mapping odd wheel classes `W_{2k+1}` to nonzero homology classes and giving a surjective bigraded Hopf morphism `H_R x C -> Lambda_C(t) x T_C(s_3, s_5, ...)`.
  - **Deformed Differential & `K(Z)` Computation (`Theorem thm:main 2`):** Shows that under the tadpole twist `nabla = (1/2) T` (`d + nabla`) and deformed sharbly differential `d + D`, `Phi : (U^c G_0^+, d + nabla) -> (B, d + D)` is a quasi-isomorphism of dg Hopf algebras whose homology recovers `Q[t, W_3, W_5, W_7, ...] ~= H_*(BK(Z); Q)`.
- **Verification:** `verify_graph_complex_gln_sharbly.py` + `GraphComplexGlnSharbly.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
