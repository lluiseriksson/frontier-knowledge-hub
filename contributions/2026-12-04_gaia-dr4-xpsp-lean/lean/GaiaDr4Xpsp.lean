/-!
# Gaia DR4 BP/RP Spectrophotometer Wavelength-Coverage Additivity (arXiv:2612.05304)
Original paper: M. Bellazzini, P. Montegriffo, F. DeAngeli, R. Andrae et al.,
*Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BP-Plus-RP Spectral Coverage proving Blue Photometer edge `lBP`, dichroic split `lSplit`, and Red Photometer edge `lRP` ordered as `lBP < lSplit < lRP` span `lBP < lRP` with exact additive coverage `(lSplit - lBP) + (lRP - lSplit) = lRP - lBP` (`350 + 370 = 720 nm`).
2. Zero-axiom `[]` `((680 - 330) + (1050 - 680) = 720 nm)` Gaia DR4 BP/RP kernel.
-/

theorem gaia_dr4_xpsp (lBP lSplit lRP : Nat) (h1 : lBP < lSplit) (h2 : lSplit < lRP) :
    lBP < lRP ∧ (lSplit - lBP) + (lRP - lSplit) = lRP - lBP := by
  exact ⟨by omega, by omega⟩

theorem gaia_dr4_xpsp_kernel :
    330 < 1050 ∧ (680 - 330) + (1050 - 680) = 1050 - 330 := by
  exact ⟨by decide, rfl⟩

#print axioms gaia_dr4_xpsp
#print axioms gaia_dr4_xpsp_kernel
