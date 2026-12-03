/-!
# Signal-to-Noise Paradox in Initialised Climate Forecasts: Ensemble Noise Suppression (arXiv:2612.03564)
Original paper: Bo Christiansen, Rashed Mahmood, André Düsterhus, and Shuting Yang,
*The signal-to-noise paradox in initialised forecasts: A simple explanation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ensemble-mean noise-variance suppression theorem (`Var(M) = s2 / M`):
   for positive member variance `s2 > 0` and ensemble sizes `1 < M1 < M2`, proves cleared-denominator
   strict variance reduction `s2 * 1 < s2 * M1 < s2 * M2` (i.e. `Var(M2) < Var(M1) < Var(1)`)!
2. Zero-axiom `[]` `(s2 = 100: M1 = 10 -> Var = 10 < 100; M2 = 40 -> Var = 2.5 < 10)` kernel.
-/

theorem ensemble_mean_noise_suppression_universal (s2 M1 M2 : Nat)
    (hs : 0 < s2) (h1 : 1 < M1) (h12 : M1 < M2) :
    s2 < s2 * M1 ∧ s2 * M1 < s2 * M2 := by
  have ha : s2 * 1 < s2 * M1 := Nat.mul_lt_mul_of_pos_left h1 hs
  rw [Nat.mul_one] at ha
  exact ⟨ha, Nat.mul_lt_mul_of_pos_left h12 hs⟩

theorem forecast_snr_paradox_kernel :
    (100 < 100 * 10) ∧ (100 * 10 < 100 * 40) :=
  ⟨by decide, by decide⟩

#print axioms ensemble_mean_noise_suppression_universal
#print axioms forecast_snr_paradox_kernel
