/-!
# Bounded-Reflex Grasping Motor Joule-Heat Quadratic Dominance (arXiv:2612.00981)
Original paper: Zhaohui Yang, Baoyi Huang,
*Bounded Reflexes Below the Policy: Robust Grasping with Less Motor Heat*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal motor-heating dominance proving capping reflex current strictly below peak current (`iRef < iMax`) with positive winding resistance (`1 <= R`) strictly cuts quadratic Joule heat dissipation (`iRef * iRef * R < iMax * iMax * R`):
2. Zero-axiom `[]` `(3, 7, 4)` bounded-reflex kernel.
-/

theorem bounded_reflex_heat_dom (iRef iMax R : Nat) (hi : iRef < iMax) (hR : 1 ≤ R) :
    iRef * iRef * R < iMax * iMax * R := by
  have h1 : iRef * iRef ≤ iRef * iMax := Nat.mul_le_mul_left iRef (by omega)
  have h2 : iRef * iMax < iMax * iMax := Nat.mul_lt_mul_of_pos_right hi (by omega)
  have hsq : iRef * iRef < iMax * iMax := Nat.lt_of_le_of_lt h1 h2
  exact Nat.mul_lt_mul_of_pos_right hsq (by omega)

theorem bounded_reflex_kernel : 3 * 3 * 4 = 36 ∧ 7 * 7 * 4 = 196 := by
  exact ⟨rfl, rfl⟩

#print axioms bounded_reflex_heat_dom
#print axioms bounded_reflex_kernel
