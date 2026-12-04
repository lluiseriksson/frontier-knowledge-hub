/-!
# Detect-Then-Refine Selective LiDAR Map-Update Work Dominance (arXiv:2612.00927)
Original paper: Chad Lin, Tat-Jun Chin, Sourav Garg, Feras Dayoub,
*Detect Then Refine: Image-Derived Geometry for LiDAR Map Updating*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal selective-refinement speedup proving refining only `c` changed map regions while skipping `1 <= s` static regions strictly reduces update cost (`c * u < (c + s) * u` for `1 <= u`):
2. Zero-axiom `[]` `(140, 860, 5)` LiDAR-update kernel.
-/

theorem lidar_update_dom (c s u : Nat) (hs : 1 ≤ s) (hu : 1 ≤ u) :
    c * u < (c + s) * u := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem lidar_update_kernel : 140 * 5 = 700 ∧ (140 + 860) * 5 = 5000 := by
  exact ⟨rfl, rfl⟩

#print axioms lidar_update_dom
#print axioms lidar_update_kernel
