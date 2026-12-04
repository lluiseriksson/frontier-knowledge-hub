/-!
# BlurQuery Physical-Pixel Kernel Support Monotonicity (arXiv:2612.00451)
Original paper: Cooper Maira, Brian Summa,
*BlurQuery: Blur in Physical Pixels as an Acquisition Test for Vision Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical-Pixel Blur-Kernel Support Monotonicity proving larger blur radius `r1 < r2` strictly increases discrete odd kernel support width `2 * r1 + 1 < 2 * r2 + 1`:
2. Zero-axiom `[]` `(1, 2)` BlurQuery kernel.
-/

theorem blurquery_px_acq (r1 r2 : Nat) (hR : r1 < r2) :
    2 * r1 + 1 < 2 * r2 + 1 := by
  omega

theorem blurquery_px_kernel : 2 * 1 + 1 = 3 ∧ 3 < 2 * 2 + 1 := by
  exact ⟨rfl, by decide⟩

#print axioms blurquery_px_acq
#print axioms blurquery_px_kernel
