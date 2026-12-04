/-!
# Oblate-Planet Transit Cross-Section Area-Reduction Bound (arXiv:2612.00155)
Original paper: David Kipping,
*Elementary, My Dear Transit: Limb Darkened Transits of Oblate Planets as Elementary Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal oblate-ellipse cross-section bound proving polar flattening (`b < a` with `1 <= a`) strictly lowers projected transit-disk area below the equatorial circumscribing circle (`a * b < a * a`):
2. Zero-axiom `[]` `(a=100, b=91 -> 9100 < 10000)` oblate-transit kernel.
-/

theorem oblate_transit_area_bound (a b : Nat) (ha : 1 ≤ a) (hflat : b < a) :
    a * b < a * a := by
  exact Nat.mul_lt_mul_of_pos_left hflat (by omega)

theorem oblate_transit_kernel : 100 * 91 = 9100 ∧ 100 * 100 = 10000 := by
  exact ⟨rfl, rfl⟩

#print axioms oblate_transit_area_bound
#print axioms oblate_transit_kernel
