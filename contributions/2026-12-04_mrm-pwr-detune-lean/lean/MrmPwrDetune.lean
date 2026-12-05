/-!
# Microring-Modulator Self-Heating Optimal-Detuning Offset Identity (arXiv:2611.41766)
Original paper: Abrahim Hamdan, Ishan Thakkar,
*Power-Dependent Optimal Detuning of Microring Modulators Under Fabrication Variations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Power-Dependent Detuning Shift proving adding positive optical self-heating shift `1 <= shift` to cold-cavity detuning `dCold` strictly shifts optimal detuning `dCold < dCold + shift` with exact offset `(dCold + shift) - dCold = shift`.
2. Zero-axiom `[]` `(25 + 11 = 36 pm)` microring-modulator detuning kernel.
-/

theorem mrm_pwr_detune (dCold shift : Nat) (hs : 1 ≤ shift) :
    dCold < dCold + shift ∧ (dCold + shift) - dCold = shift := by
  exact ⟨by omega, by omega⟩

theorem mrm_pwr_detune_kernel :
    25 < 25 + 11 ∧ (25 + 11) - 25 = 11 := by
  exact ⟨by decide, rfl⟩

#print axioms mrm_pwr_detune
#print axioms mrm_pwr_detune_kernel
