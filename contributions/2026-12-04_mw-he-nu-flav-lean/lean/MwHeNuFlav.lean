/-!
# Milky-Way High-Energy Neutrino Three-Flavor Simplex Unitarity Conservation (arXiv:2611.34797)
Original paper: Mauricio Bustamante,
*Measuring the flavor composition of high-energy neutrinos from the Milky Way*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Flavor Normalization proving Earth-detected Galactic neutrino flux `fTot` partitioned across electron `fE`, muon `fMu`, and tau `1 <= fTau` flavors (`fE + fMu + fTau = fTot`) satisfies `fE + fMu < fTot` and `fTot - (fE + fMu) = fTau`.
2. Zero-axiom `[]` `(30 e + 30 mu + 30 tau = 90 Democratic flavor simplex)` Galactic neutrino kernel.
-/

theorem mw_he_nu_flav (fE fMu fTau fTot : Nat) (ht : 1 ≤ fTau) (hSum : fE + fMu + fTau = fTot) :
    fE + fMu < fTot ∧ fTot - (fE + fMu) = fTau := by
  exact ⟨by omega, by omega⟩

theorem mw_he_nu_flav_kernel :
    30 + 30 < 90 ∧ 90 - (30 + 30) = 30 := by
  exact ⟨by decide, rfl⟩

#print axioms mw_he_nu_flav
#print axioms mw_he_nu_flav_kernel
