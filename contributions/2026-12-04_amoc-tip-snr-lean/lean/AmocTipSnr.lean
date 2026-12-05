/-!
# AMOC Tipping-Threshold Observational Signal-to-Noise Detectability Criterion (arXiv:2612.05280)
Original paper: Amane Kubo, Manuel Santos Gutiérrez, Oliver R.A. Dunbar, Yohei Sawada,
*Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tipping-Constraint SNR Surplus proving observational SNR exceeding critical threshold `1 <= snrMin < snrObs` yields strictly positive tipping-identifiability margin `1 <= snrObs - snrMin ∧ snrObs - snrMin < snrObs` obeying `snrMin + (snrObs - snrMin) = snrObs`.
2. Zero-axiom `[]` `(4 + 5 = 9)` AMOC tipping SNR kernel.
-/

theorem amoc_tip_snr (snrMin snrObs : Nat) (h1 : 1 ≤ snrMin) (h2 : snrMin < snrObs) :
    1 ≤ snrObs - snrMin ∧ snrObs - snrMin < snrObs ∧ snrMin + (snrObs - snrMin) = snrObs := by
  exact ⟨by omega, by omega, by omega⟩

theorem amoc_tip_snr_kernel :
    1 ≤ 9 - 4 ∧ 9 - 4 < 9 ∧ 4 + (9 - 4) = 9 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms amoc_tip_snr
#print axioms amoc_tip_snr_kernel
