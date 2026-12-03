/-!
# Colliding Winds in `HD 96670` (O + Stripped He Binary): Ram-Pressure Stagnation Equivalence (arXiv:2612.04200)
Original paper: U. İşsever, J. van den Eijnden, J. Bodensteiner, B. Marcote, M. Stoop, and S. Brands,
*The black hole impostor `HD 96670` has a variable radio counterpart: evidence for colliding winds in a O + stripped helium star binary*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal colliding-wind ram-pressure stagnation equivalence theorem (`p1 * r2² = p2 * r1²`):
   for positive wind momentum fluxes `p1, p2 > 0` and positive standoff distances `r1, r2 > 0`
   balancing `p1 * (r2 * r2) = p2 * (r1 * r1)`, proves `p2 < p1 ↔ r2 < r1`
   (the stronger O-star wind pushes the shock stagnation apex strictly closer to the stripped star!).
2. Zero-axiom `[]` `(p1 = 9, p2 = 1 -> r1 = 3 > 1 = r2: 9 * 1² = 1 * 3²)` kernel.
-/

private theorem sq_lt_iff {a b : Nat} (_ha : 0 < a) (_hb : 0 < b) : a < b ↔ a * a < b * b := by
  constructor
  · intro h
    have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt h)
    have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right h (by omega)
    omega
  · intro hsq
    match Nat.decLt a b with
    | isTrue h => exact h
    | isFalse h =>
        have hle : b * b ≤ a * a := Nat.mul_le_mul (by omega) (by omega)
        omega

theorem colliding_wind_stagnation_iff_universal (p1 p2 r1 r2 : Nat)
    (_hp1 : 0 < p1) (hp2 : 0 < p2) (hr1 : 0 < r1) (hr2 : 0 < r2)
    (hbal : p1 * (r2 * r2) = p2 * (r1 * r1)) :
    p2 < p1 ↔ r2 < r1 := by
  have hr2sq : 0 < r2 * r2 := Nat.mul_pos hr2 hr2
  constructor
  · intro hp
    apply (sq_lt_iff hr2 hr1).mpr
    match Nat.decLt (r2 * r2) (r1 * r1) with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : p2 * (r1 * r1) ≤ p2 * (r2 * r2) := Nat.mul_le_mul_left p2 (by omega)
        have h2 : p2 * (r2 * r2) < p1 * (r2 * r2) := Nat.mul_lt_mul_of_pos_right hp hr2sq
        omega
  · intro hr
    have hrsq : r2 * r2 < r1 * r1 := (sq_lt_iff hr2 hr1).mp hr
    match Nat.decLt p2 p1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : p2 * (r2 * r2) < p2 * (r1 * r1) := Nat.mul_lt_mul_of_pos_left hrsq hp2
        have h2 : p1 * (r2 * r2) ≤ p2 * (r2 * r2) := Nat.mul_le_mul_right (r2 * r2) (by omega)
        omega

theorem hd96670_colliding_wind_kernel :
    (9 * (1 * 1) = 1 * (3 * 3)) ∧ (1 < 9) ∧ (1 < 3) :=
  ⟨rfl, by decide, by decide⟩

#print axioms colliding_wind_stagnation_iff_universal
#print axioms hd96670_colliding_wind_kernel
