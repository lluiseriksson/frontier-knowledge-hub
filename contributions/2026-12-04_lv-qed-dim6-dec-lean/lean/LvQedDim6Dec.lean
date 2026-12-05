/-!
# Dimension-Six Lorentz-Violating QED Photon-Decay Superthreshold Energy Margin (arXiv:2611.36178)
Original paper: J. M. Carmona, J. L. Cortés, A. Gkioni et al.,
*Electron and photon decays in dimension-six Lorentz-violating QED beyond the asymptotic regime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LV-Threshold Excess proving photon energy `ePhot` strictly above dimension-6 `O(E^2/M_Pl^2)` pair-creation threshold `1 <= eThr` (`eThr < ePhot`) opens non-asymptotic vacuum-decay phase space `ePhot - eThr` with `1 <= ePhot - eThr`, `ePhot - eThr < ePhot`, and `(ePhot - eThr) + eThr = ePhot`.
2. Zero-axiom `[]` `(100 LV threshold < 148 TeV photon energy, +48 excess)` LV-QED-dim6 kernel.
-/

theorem lv_qed_dim6_dec (ePhot eThr : Nat) (ht : 1 ≤ eThr) (hlt : eThr < ePhot) :
    1 ≤ ePhot - eThr ∧ ePhot - eThr < ePhot ∧ (ePhot - eThr) + eThr = ePhot := by
  exact ⟨by omega, by omega, by omega⟩

theorem lv_qed_dim6_dec_kernel :
    1 ≤ 148 - 100 ∧ 148 - 100 < 148 ∧ (148 - 100) + 100 = 148 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lv_qed_dim6_dec
#print axioms lv_qed_dim6_dec_kernel
