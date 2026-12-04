/-!
# AgriTATSR Thermal Super-Resolution Area-Upscaling Exact Identity (arXiv:2612.04969)
Original paper: Phan Nguyen Phu, Minh Tran Quang, Sang Nguyen Quang, Dang Bui Dinh,
*AgriTATSR: Agricultural Task-Aware Thermal Super-Resolution for Crop Water Stress Assessment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D Thermal-Grid Area Scaling Identity proving upscaling an `h * w` thermal canopy map by integer scale factor `s` yields exact high-resolution pixel count `(h * s) * (w * s) = (h * w) * (s * s)`:
2. Zero-axiom `[]` `(64, 64, 4)` AgriTATSR thermal-SR kernel.
-/

theorem agritatsr_therm (h w s : Nat) :
    (h * s) * (w * s) = (h * w) * (s * s) := by
  rw [Nat.mul_assoc, Nat.mul_left_comm s w s, ← Nat.mul_assoc h w (s * s)]

theorem agritatsr_kernel : (64 * 4) * (64 * 4) = (64 * 64) * (4 * 4) := by
  rfl

#print axioms agritatsr_therm
#print axioms agritatsr_kernel
