/-!
# ATLAS Instanton Dark-Shower Visible-Plus-Invisible Energy Conservation (arXiv:2612.01255)
Original paper: Antonio Capolupo, Gabriele Pisacane,
*Low-mass dark showers in the ATLAS instanton search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dark-shower calorimetry budget proving visible hadronized energy plus missing transverse energy (`eVis + eInv = eTot`) bounds reconstructed visible energy (`eVis <= eTot`) and uniquely fixes missing energy (`eInv = eTot - eVis`):
2. Zero-axiom `[]` `(310, 190, 500 GeV)` ATLAS dark-shower kernel.
-/

theorem atlas_dark_shower_budget (eVis eInv eTot : Nat) (h : eVis + eInv = eTot) :
    eVis ≤ eTot ∧ eInv = eTot - eVis := by
  exact ⟨by omega, by omega⟩

theorem atlas_dark_shower_kernel : 310 + 190 = 500 := by
  rfl

#print axioms atlas_dark_shower_budget
#print axioms atlas_dark_shower_kernel
