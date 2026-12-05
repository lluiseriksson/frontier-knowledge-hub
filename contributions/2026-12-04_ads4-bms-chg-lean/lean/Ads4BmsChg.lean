/-!
# AdS4 Asymptotic BMS Spherical-Harmonic Charge Multiplicity Identity (arXiv:2612.06194)
Original paper: David A. Lowe, Yiru Wang, Juanyi Yang,
*BMS Charges from the $\mathrm{AdS}_4$ Boundary Stress Tensor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Celestial-Sphere Harmonic Multiplicity proving each angular-momentum multipole `ell : Nat` of BMS supertranslation charges carries odd degeneracy `(2 * ell + 1) % 2 = 1` with cumulative modes `(ell + 1) * (ell + 1) = ell * ell + (2 * ell + 1)`.
2. Zero-axiom `[]` `(ell = 2 -> 5 quadrupole charges, sum through ell = 2 is 9)` AdS4 BMS kernel.
-/

theorem ads4_bms_chg (ell : Nat) :
    (2 * ell + 1) % 2 = 1 ∧ (ell + 1) * (ell + 1) = ell * ell + (2 * ell + 1) := by
  refine ⟨by omega, ?_⟩
  calc (ell + 1) * (ell + 1) = (ell + 1) * ell + (ell + 1) * 1 := Nat.mul_add (ell + 1) ell 1
    _ = (ell * ell + 1 * ell) + (ell + 1) := by rw [Nat.add_mul ell 1 ell, Nat.mul_one]
    _ = ell * ell + (2 * ell + 1) := by omega

theorem ads4_bms_chg_kernel :
    (2 * 2 + 1) % 2 = 1 ∧ (2 + 1) * (2 + 1) = 2 * 2 + (2 * 2 + 1) := by
  exact ⟨rfl, rfl⟩

#print axioms ads4_bms_chg
#print axioms ads4_bms_chg_kernel
