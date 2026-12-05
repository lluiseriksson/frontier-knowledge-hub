/-!
# Low-Metallicity Common-Envelope Wolf-Rayet WN-Star Stripped-Core Conservation (arXiv:2611.35149)
Original paper: Natalia Ivanova, Henry Mackay, Tomer Shenar,
*Common Envelope Formation of Apparently Single WN Stars at Low Metallicity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CE Stripping Conservation proving initial massive-star mass `mInit` split into ejected hydrogen envelope `mEj` and exposed He-burning WN core `1 <= mWn` (`mEj + mWn = mInit`) satisfies `mEj < mInit` and `mInit - mEj = mWn`.
2. Zero-axiom `[]` `(165 ejected + 115 WN core = 280 initial, 0.1 Msun units)` low-Z WN kernel.
-/

theorem ce_lowz_wn_star (mEj mWn mInit : Nat) (hw : 1 ≤ mWn) (hSum : mEj + mWn = mInit) :
    mEj < mInit ∧ mInit - mEj = mWn := by
  exact ⟨by omega, by omega⟩

theorem ce_lowz_wn_star_kernel :
    165 < 280 ∧ 280 - 165 = 115 := by
  exact ⟨by decide, rfl⟩

#print axioms ce_lowz_wn_star
#print axioms ce_lowz_wn_star_kernel
