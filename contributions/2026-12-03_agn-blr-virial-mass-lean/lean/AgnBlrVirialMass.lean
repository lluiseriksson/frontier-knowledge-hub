/-!
# AGN Broad-Line-Region Virial Black-Hole Mass Radius Monotonicity (arXiv:2612.02603)
Original paper: Hagai Netzer,
*Revisiting broad line region size and black hole mass measurements in AGN samples*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal virial black-hole mass monotonicity proving larger BLR radius `r1 <= r2` at fixed virial factor `f` and velocity-squared `v2` guarantees `f * r1 * v2 <= f * r2 * v2`:
2. Zero-axiom `[]` AGN virial-mass kernel.
-/

theorem agn_virial_mass_radius_mono (f v2 r1 r2 : Nat) (h : r1 ≤ r2) :
    f * r1 * v2 ≤ f * r2 * v2 := by
  exact Nat.mul_le_mul_right v2 (Nat.mul_le_mul_left f h)

theorem agn_virial_kernel : 4 * 10 * 25 = 1000 ∧ 4 * 18 * 25 = 1800 := by
  exact ⟨rfl, rfl⟩

#print axioms agn_virial_mass_radius_mono
#print axioms agn_virial_kernel
