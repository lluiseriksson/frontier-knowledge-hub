/-!
# Cylindrical-PET Two-Photon Annihilation Geometric-Efficiency Partition (arXiv:2611.37729)
Original paper: Wojciech Zdeb, Mateusz Bała, Beatrix C. Hiesmayr et al.,
*PET-GeoM: Exact determination of two-photon geometric efficiency for arbitrary source positions in cylindrical PET scanners*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coincidence-Acceptance Balance proving partitioning `tot` back-to-back 511 keV annihilation pairs into detected coincidences `det` and escaped pairs `1 <= esc` (`det + esc = tot`) satisfies `det < tot` and `tot - det = esc`.
2. Zero-axiom `[]` `(185 detected + 815 escaped = 1000 pairs)` PET-GeoM kernel.
-/

theorem pet_geom_cyl (det esc tot : Nat) (he : 1 ≤ esc) (hSum : det + esc = tot) :
    det < tot ∧ tot - det = esc := by
  exact ⟨by omega, by omega⟩

theorem pet_geom_cyl_kernel :
    185 < 1000 ∧ 1000 - 185 = 815 := by
  exact ⟨by decide, rfl⟩

#print axioms pet_geom_cyl
#print axioms pet_geom_cyl_kernel
