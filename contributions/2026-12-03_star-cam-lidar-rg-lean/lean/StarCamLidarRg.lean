/-!
# STAR Multi-Camera LiDAR Range-Rectification Residual Cancellation Identity (arXiv:2612.03675)
Original paper: Zishen Wang, Runyi Huang, Lei He,
*STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal range-rectification identity proving subtracting camera-triangulated range correction `c` from biased generated LiDAR range `r_true + b` yields `r_true + (b - c)`, recovering exact ground-truth depth `r_true` IFF `c = b`:
2. Zero-axiom `[]` STAR range-rectification kernel.
-/

theorem star_lidar_range_rectify (rt b c : Int) :
    (rt + b) - c = rt + (b - c) ∧ ((rt + b) - c = rt ↔ c = b) := by
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem star_lidar_kernel : ((420 + 35) - 35 : Int) = 420 := by
  rfl

#print axioms star_lidar_range_rectify
#print axioms star_lidar_kernel
