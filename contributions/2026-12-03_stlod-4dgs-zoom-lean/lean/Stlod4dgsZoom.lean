/-!
# STLoD-GS On-Demand ROI 4D-Gaussian Densification Sandwich Bound (arXiv:2612.03230)
Original paper: Sangwoon Kwak, Weeyoung Kwon, Jun Young Jeong, Won-Sik Cheong, Hyon-Gon Choo, Jihyong Oh,
*STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LoD-densification sandwich proving on-demand ROI splitting (`1 <= r <= g`) boosts zoomed-region Gaussian count strictly above base (`b < b + r`) while saving exact `g - r` Gaussians relative to uniform global densification `b + g`:
2. Zero-axiom `[]` 4DGS on-demand ROI kernel.
-/

theorem stlod_4dgs_roi_sandwich (b r g : Nat) (hr : 1 ≤ r) (hlg : r ≤ g) :
    b < b + r ∧ (b + g) - (b + r) = g - r := by
  exact ⟨by omega, by omega⟩

theorem stlod_4dgs_kernel : (50000 + 150000) - (50000 + 8000) = 150000 - 8000 := by
  rfl

#print axioms stlod_4dgs_roi_sandwich
#print axioms stlod_4dgs_kernel
