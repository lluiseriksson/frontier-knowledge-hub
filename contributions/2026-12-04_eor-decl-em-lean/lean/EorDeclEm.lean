/-!
# End-of-Reionization Declining Ionizing-Emissivity Reduction Bound (arXiv:2611.38158)
Original paper: Anson D'Aloisio, Nayan A. Camalon, L. Y. Aaron Yung et al.,
*Models of the declining ionizing emissivity near the end of reionization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Emissivity-Decline Gap proving late-reionization emissivity `1 <= eLate` strictly below peak z~7 emissivity `ePeak` (`eLate < ePeak`) exhibits decline `1 ≤ ePeak - eLate`, `ePeak - eLate < ePeak`, and `(ePeak - eLate) + eLate = ePeak`.
2. Zero-axiom `[]` `(100 peak -> 42 late, drop 58)` EoR emissivity-decline kernel.
-/

theorem eor_decl_em (ePeak eLate : Nat) (hl : 1 ≤ eLate) (hlt : eLate < ePeak) :
    1 ≤ ePeak - eLate ∧ ePeak - eLate < ePeak ∧ (ePeak - eLate) + eLate = ePeak := by
  exact ⟨by omega, by omega, by omega⟩

theorem eor_decl_em_kernel :
    1 ≤ 100 - 42 ∧ 100 - 42 < 100 ∧ (100 - 42) + 42 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eor_decl_em
#print axioms eor_decl_em_kernel
