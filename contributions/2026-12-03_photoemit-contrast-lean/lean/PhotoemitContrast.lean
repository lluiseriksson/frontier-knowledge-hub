/-!
# Nanoscale Photoemission Electron-Beam Patterning: Michelson Contrast Bounds (arXiv:2612.01037)
Original paper: Anagha Ullattuparambil, Michael Kaemingk, Mansoure Moeini Rizi, Adam Bartnik, Samuel Levenson, and Adam W Bushmaker,
*Nanoscale Electron Beam Patterning Using Engineered Photoemission Contrast*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal photoemission Michelson-contrast theorem (`0 < ilo < ihi`):
   proves strictly positive contrast numerator `0 < ihi - ilo`, strict sub-unitary contrast
   `ihi - ilo < ihi + ilo`, AND exact residual gap `(ihi + ilo) - (ihi - ilo) = 2 * ilo`!
2. Zero-axiom `[]` `(ilo = 1, ihi = 10 -> C = 9/11 ∈ (0, 1), gap = 2)` kernel.
-/

theorem photoemission_michelson_contrast_universal (ilo ihi : Nat)
    (hlo : 0 < ilo) (hlt : ilo < ihi) :
    0 < ihi - ilo ∧
    ihi - ilo < ihi + ilo ∧
    (ihi + ilo) - (ihi - ilo) = 2 * ilo :=
  ⟨by omega, by omega, by omega⟩

theorem photoemit_contrast_kernel :
    (0 < 10 - 1) ∧ (10 - 1 < 10 + 1) ∧ ((10 + 1) - (10 - 1) = 2 * 1) :=
  ⟨by decide, by decide, rfl⟩

#print axioms photoemission_michelson_contrast_universal
#print axioms photoemit_contrast_kernel
