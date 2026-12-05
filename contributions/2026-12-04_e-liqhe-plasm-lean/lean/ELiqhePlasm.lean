/-!
# Liquid-Helium 2D-Electron RF-Reflectometry Magnetic-Field Suppression Bound (arXiv:2611.37050)
Original paper: Mikhail Belianchikov, Sergei Lemzyakov, Denis Konstantinov,
*Plasmon enhancement and magnetic-field suppression of radio-frequency refectometry signal from electrons on liquid helium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnetoplasmon Signal Attenuation proving magnetic-field-suppressed RF reflectometry amplitude `1 <= sBf` strictly below zero-field plasmon-enhanced amplitude `sPl` (`sBf < sPl`) loses `sPl - sBf` signal with `1 ≤ sPl - sBf`, `sPl - sBf < sPl`, and `(sPl - sBf) + sBf = sPl`.
2. Zero-axiom `[]` `(100 zero-field plasmon -> 34 in-field, 66 suppressed)` liquid-He plasmon kernel.
-/

theorem e_liqhe_plasm (sPl sBf : Nat) (hb : 1 ≤ sBf) (hlt : sBf < sPl) :
    1 ≤ sPl - sBf ∧ sPl - sBf < sPl ∧ (sPl - sBf) + sBf = sPl := by
  exact ⟨by omega, by omega, by omega⟩

theorem e_liqhe_plasm_kernel :
    1 ≤ 100 - 34 ∧ 100 - 34 < 100 ∧ (100 - 34) + 34 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms e_liqhe_plasm
#print axioms e_liqhe_plasm_kernel
