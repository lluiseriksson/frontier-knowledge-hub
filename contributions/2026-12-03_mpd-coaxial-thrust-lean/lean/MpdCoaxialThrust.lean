/-!
# Coaxial Magnetoplasmadynamic Plasma Gun: Maecker Quadratic Thrust Law (arXiv:2612.03032)
Original paper: Jared K. Smythe and Uri Shumlak,
*Neutral Gas Loading and Drive Voltage Effects on Magnetoplasmadynamic Acceleration Characteristics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Maecker coaxial electromagnetic-thrust theorem (`F = c * I²`):
   for positive coaxial geometric factor `c > 0` and drive current `I : Int` (`I ≠ 0`), proves:
   - Polarity invariance `c * ((-I) * (-I)) = c * (I * I) > 0`,
   - Exact quadrupling under current doubling `c * ((2 * I) * (2 * I)) = 4 * (c * (I * I))`!
2. Zero-axiom `[]` `(c = 3, I = 10 -> F = 300; I = 20 -> F = 1200 = 4 * 300)` kernel.
-/

theorem maecker_mpd_thrust_quadratic_universal (c I : Int) (hc : 0 < c) (hI : I ≠ 0) :
    c * ((-I) * (-I)) = c * (I * I) ∧
    0 < c * (I * I) ∧
    c * ((2 * I) * (2 * I)) = 4 * (c * (I * I)) := by
  have hI2 : 0 < I * I := by
    match Int.decLt 0 I with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse hnp =>
        have hn : 0 < -I := by omega
        have h1 : 0 < (-I) * (-I) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  have h4 : (2 * I) * (2 * I) = 4 * (I * I) := by
    rw [Int.mul_assoc 2 I (2 * I), Int.mul_left_comm I 2 I, ← Int.mul_assoc 2 2 (I * I)]; rfl
  exact ⟨by rw [Int.neg_mul_neg], Int.mul_pos hc hI2, by rw [h4, Int.mul_left_comm c 4 (I * I)]⟩

theorem mpd_coaxial_thrust_kernel :
    ((3 * (20 * 20) : Int) = 4 * (3 * (10 * 10))) ∧ ((3 * ((-10) * (-10)) : Int) = 300) :=
  ⟨rfl, rfl⟩

#print axioms maecker_mpd_thrust_quadratic_universal
#print axioms mpd_coaxial_thrust_kernel
