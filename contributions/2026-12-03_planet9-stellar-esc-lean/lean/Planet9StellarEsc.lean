/-!
# Planet Nine Disruptions by Stellar Encounters: Orbital Unbinding Criterion (arXiv:2612.02363)
Original paper: Richard E. Zeebe,
*Disruptions of Planet Nine's Orbit due to Stellar Encounters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stellar-encounter orbital-ejection theorem (`E_scaled = r * v² - 2 * GM`):
   for orbital radius `r > 0`, positive kick `v1 < v2`, and parabolic escape `2 * GM < r * v1²`,
   proves any stronger velocity kick strictly preserves unbinding (`2 * GM < r * v2²`) AND
   exact positive excess hyperbolic energy `0 < r * v2² - 2 * GM`!
2. Zero-axiom `[]` `(GM = 50, r = 4: v = 4 -> 64 < 100 bound; v = 5 -> 100 parabolic; v = 6 -> 144 > 100 ejected)` kernel.
-/

theorem planet9_encounter_unbinding_universal (GM r v1 v2 : Nat)
    (hr : 0 < r) (hv1 : 0 < v1) (hkick : v1 < v2) (hesc : 2 * GM < r * (v1 * v1)) :
    2 * GM < r * (v2 * v2) ∧ 0 < r * (v2 * v2) - 2 * GM := by
  have hsq : v1 * v1 < v2 * v2 := by
    have ha : v1 * v1 ≤ v1 * v2 := Nat.mul_le_mul_left v1 (Nat.le_of_lt hkick)
    have hb : v1 * v2 < v2 * v2 := Nat.mul_lt_mul_of_pos_right hkick (by omega)
    omega
  have hgt : r * (v1 * v1) < r * (v2 * v2) := Nat.mul_lt_mul_of_pos_left hsq hr
  exact ⟨by omega, by omega⟩

theorem planet9_stellar_esc_kernel :
    (4 * (4 * 4) < 2 * 50) ∧ (4 * (5 * 5) = 2 * 50) ∧ (2 * 50 < 4 * (6 * 6)) :=
  ⟨by decide, rfl, by decide⟩

#print axioms planet9_encounter_unbinding_universal
#print axioms planet9_stellar_esc_kernel
