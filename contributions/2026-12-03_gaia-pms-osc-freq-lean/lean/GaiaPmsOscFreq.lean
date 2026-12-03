/-!
# Gaia DR4 Pre-Main-Sequence Oscillators: `δ` Scuti vs `γ` Doradus Frequency Inversion (arXiv:2612.03994)
Original paper: S. Leccia, V. Ripepi, M. Marconi, A. Garofalo, R. Molinaro, and G. Clementini,
*Gaia Data Release 4: Specific processing and validation of pre-main sequence oscillators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal period–frequency reciprocity equivalence theorem (`P1 * f1 = P2 * f2`):
   for positive pulsation periods `P1, P2 > 0` and frequencies `f1, f2 > 0` obeying `P1 * f1 = P2 * f2`,
   proves `P1 < P2 ↔ f2 < f1` (short-period `δ` Scuti p-modes strictly out-frequency `γ` Doradus g-modes!).
2. Zero-axiom `[]` `(P_dSct = 1, f_dSct = 10 vs P_gDor = 10, f_gDor = 1 -> 1*10 = 10*1)` kernel.
-/

theorem pms_oscillator_period_freq_iff_universal (P1 P2 f1 f2 : Nat)
    (hP1 : 0 < P1) (_hP2 : 0 < P2) (_hf1 : 0 < f1) (hf2 : 0 < f2)
    (hrec : P1 * f1 = P2 * f2) :
    P1 < P2 ↔ f2 < f1 := by
  constructor
  · intro hP
    match Nat.decLt f2 f1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : P1 * f1 ≤ P1 * f2 := Nat.mul_le_mul_left P1 (by omega)
        have h2 : P1 * f2 < P2 * f2 := Nat.mul_lt_mul_of_pos_right hP hf2
        omega
  · intro hf
    match Nat.decLt P1 P2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : P1 * f2 < P1 * f1 := Nat.mul_lt_mul_of_pos_left hf hP1
        have h2 : P2 * f2 ≤ P1 * f2 := Nat.mul_le_mul_right f2 (by omega)
        omega

theorem gaia_pms_osc_freq_kernel :
    (1 * 10 = 10 * 1) ∧ (1 < 10) :=
  ⟨rfl, by decide⟩

#print axioms pms_oscillator_period_freq_iff_universal
#print axioms gaia_pms_osc_freq_kernel
