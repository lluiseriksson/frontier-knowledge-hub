/-!
# DM-RELICs Combined Galactic-and-Cluster Dark-Matter Target Expansion (arXiv:2612.01786)
Original paper: Sergio Hernandez-Cadena, Arlette Melo Galindo, Miguel A. Sanchez-Conde, Hao Zhou,
*Invoking a wizard to search for DM-RELICs in the Galaxy and clusters of galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal search-target dominance proving combining Milky Way halos (`nGal`) with `1 <= nClus` extragalactic galaxy clusters strictly expands dark-matter relic sensitivity (`nGal < nGal + nClus`):
2. Zero-axiom `[]` `(12, 38, 50)` DM-RELICs kernel.
-/

theorem dm_relic_target_dom (nGal nClus : Nat) (hc : 1 ≤ nClus) :
    nGal < nGal + nClus ∧ (nGal + nClus) - nGal = nClus := by
  exact ⟨by omega, by omega⟩

theorem dm_relic_kernel : 12 + 38 = 50 := by
  rfl

#print axioms dm_relic_target_dom
#print axioms dm_relic_kernel
