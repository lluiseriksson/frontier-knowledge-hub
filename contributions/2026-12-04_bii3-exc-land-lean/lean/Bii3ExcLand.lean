/-!
# Layered BiI3 Defect-Dark-Bright Exciton Energy Hierarchy (arXiv:2612.05300)
Original paper: Valentina Gosetti, Halyna Okrepka, Lorenzo Franzini, Selene Mor, Matteo Cossetto, Jorge Cervantes-Villanueva, Fulvio Paleari, Davide Sangalli, Alejandro Molina-Sánchez, Simon Mellaerts, Jin Won Seo, Masaru Kuno, Stefania Pagliara,
*Mapping the rich exciton landscape in the layered BiI$_3$: Bright, Dark, and Defect-Bound States*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exciton-Manifold Energy Ordering proving ordered defect-bound, dark, and bright excitons `eDef < eDk < eBr` satisfy strict overall binding depth `eDef < eBr` with exact sub-gap additivity `(eDk - eDef) + (eBr - eDk) = eBr - eDef`.
2. Zero-axiom `[]` `((1880 - 1650) + (2040 - 1880) = 390 meV)` BiI3 exciton kernel.
-/

theorem bii3_exc_land (eDef eDk eBr : Nat) (h1 : eDef < eDk) (h2 : eDk < eBr) :
    eDef < eBr ∧ (eDk - eDef) + (eBr - eDk) = eBr - eDef := by
  exact ⟨by omega, by omega⟩

theorem bii3_exc_land_kernel :
    1650 < 2040 ∧ (1880 - 1650) + (2040 - 1880) = 2040 - 1650 := by
  exact ⟨by decide, rfl⟩

#print axioms bii3_exc_land
#print axioms bii3_exc_land_kernel
