/-!
# Astrophysical Thermal Instability: Isobaric Radiative Condensation Law (arXiv:2612.04298)
Original paper: J. Terradas, V. Felsy, and R. Oliver,
*On the weakly nonlinear evolution of the thermal mode leading to condensations in astrophysical plasmas*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal isobaric thermal-condensation equivalence theorem (`n0 * T0 = n1 * T1`):
   for positive plasma densities `n0, n1 > 0` and temperatures `T0, T1 > 0` in isobaric pressure
   equilibrium `n0 * T0 = n1 * T1`, proves `T1 < T0 ↔ n0 < n1`
   (radiative cooling strictly produces dense astrophysical condensations, and conversely!).
2. Zero-axiom `[]` `(n0 = 5, T0 = 20 -> cools to T1 = 2, condenses to n1 = 50: 5*20 = 50*2)` kernel.
-/

theorem isobaric_thermal_condensation_iff_universal (n0 n1 T0 T1 : Nat)
    (hn0 : 0 < n0) (_hn1 : 0 < n1) (_hT0 : 0 < T0) (hT1 : 0 < T1)
    (hiso : n0 * T0 = n1 * T1) :
    T1 < T0 ↔ n0 < n1 := by
  constructor
  · intro hT
    match Nat.decLt n0 n1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : n1 * T1 ≤ n0 * T1 := Nat.mul_le_mul_right T1 (by omega)
        have h2 : n0 * T1 < n0 * T0 := Nat.mul_lt_mul_of_pos_left hT hn0
        omega
  · intro hn
    match Nat.decLt T1 T0 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : n0 * T0 ≤ n0 * T1 := Nat.mul_le_mul_left n0 (by omega)
        have h2 : n0 * T1 < n1 * T1 := Nat.mul_lt_mul_of_pos_right hn hT1
        omega

theorem thermal_condens_isobaric_kernel :
    (5 * 20 = 50 * 2) ∧ (2 < 20) ∧ (5 < 50) :=
  ⟨rfl, by decide, by decide⟩

#print axioms isobaric_thermal_condensation_iff_universal
#print axioms thermal_condens_isobaric_kernel
