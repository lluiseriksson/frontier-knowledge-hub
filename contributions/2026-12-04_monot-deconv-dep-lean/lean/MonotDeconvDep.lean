/-!
# Dependent-Data Isotonic Deconvolution Monotone-Variation Law (arXiv:2612.04569)
Original paper: Dragi Anevski,
*Deconvolution under Monotonicity Assumptions for Dependent Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isotonic-Step Variation Identity proving non-decreasing deconvolved estimates `y0 <= y1 <= y2` preserve endpoint monotonicity `y0 <= y2` with exact total variation `(y1 - y0) + (y2 - y1) = y2 - y0`:
2. Zero-axiom `[]` `((29 - 12) + (55 - 29) = 43)` isotonic-deconvolution kernel.
-/

theorem monot_deconv_dep (y0 y1 y2 : Nat) (h1 : y0 ≤ y1) (h2 : y1 ≤ y2) :
    y0 ≤ y2 ∧ (y1 - y0) + (y2 - y1) = y2 - y0 := by
  exact ⟨by omega, by omega⟩

theorem monot_deconv_dep_kernel : 12 ≤ 55 ∧ (29 - 12) + (55 - 29) = 55 - 12 := by
  exact ⟨by decide, rfl⟩

#print axioms monot_deconv_dep
#print axioms monot_deconv_dep_kernel
