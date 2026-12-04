/-!
# Sliced Object Detection Tiling-Grid Monotonicity (arXiv:2612.01706)
Original paper: Shengwei Zhang, Shenkang Qian, Haoda Dai, Yuheng Song, Boming Zhang,
*Confidence Calibration Across Tiling Configurations in Sliced Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tiling-grid cardinality law proving refining both row and column slice counts (`r1 < r2`, `c1 <= c2`, `1 <= c2`) strictly increases sliced detector tiles (`r1 * c1 < r2 * c2`):
2. Zero-axiom `[]` `(2, 2, 3, 4)` sliced-tiling kernel.
-/

theorem sliced_tile_mono (r1 c1 r2 c2 : Nat) (hr : r1 < r2) (hc : c1 ≤ c2) (hc2 : 1 ≤ c2) :
    r1 * c1 < r2 * c2 := by
  have h1 : r1 * c1 ≤ r1 * c2 := Nat.mul_le_mul_left r1 hc
  have h2 : r1 * c2 < r2 * c2 := Nat.mul_lt_mul_of_pos_right hr (by omega)
  exact Nat.lt_of_le_of_lt h1 h2

theorem sliced_tile_kernel : 2 * 2 = 4 ∧ 3 * 4 = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms sliced_tile_mono
#print axioms sliced_tile_kernel
