/-!
# Four-Nucleon 4He Coupled-Channel Breakup Threshold Ordering (arXiv:2612.01775)
Original paper: Tafat Weiss Attia, Betzalel Bazak,
*Coupled-channel four-nucleon scattering and the 0^+_2 resonance of 4He from trapped spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Resonance-Window Energy Ordering proving 0^+_2 resonance energy sandwiched between p+3H threshold and n+3He threshold (`eP3h < eRes` and `eRes < eN3he`) enforces `eP3h + 2 <= eN3he`:
2. Zero-axiom `[]` `(1981, 2021, 2058)` 4He-resonance kernel (in 10 keV units).
-/

theorem he4_trapped_res (eP3h eRes eN3he : Nat) (h1 : eP3h < eRes) (h2 : eRes < eN3he) :
    eP3h + 2 ≤ eN3he := by
  omega

theorem he4_trapped_kernel : 1981 < 2021 ∧ 2021 < 2058 ∧ 1981 + 2 ≤ 2058 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms he4_trapped_res
#print axioms he4_trapped_kernel
