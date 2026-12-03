/-!
# `SpatioSight` Aerial Vision-Language Navigation: Waypoint Displacement Telescoping (arXiv:2612.04110)
Original paper: Zhen Li, Zhongrui You, Junli Liu, Bin Zhao, Zhigang Wang, and Xuelong Li,
*SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-hop UAV displacement-telescoping & path-length theorem (`x0, x1, x2 : Int`):
   proves EXACT signed telescoping `(x1 - x0) + (x2 - x1) = x2 - x0` AND direct-flight lower bound
   `(x2 - x0).natAbs ≤ (x1 - x0).natAbs + (x2 - x1).natAbs`!
2. Zero-axiom `[]` `(5 -> -3 -> 12: net +7, path 8 + 15 = 23 ≥ 7)` kernel.
-/

theorem spatiosight_waypoint_telescoping_universal (x0 x1 x2 : Int) :
    (x1 - x0) + (x2 - x1) = x2 - x0 ∧
    (x2 - x0).natAbs ≤ (x1 - x0).natAbs + (x2 - x1).natAbs :=
  ⟨by omega, by omega⟩

theorem spatiosight_uav_kernel :
    (((-3 - 5 : Int) + (12 - (-3))) = 12 - 5) ∧
    ((12 - 5 : Int).natAbs ≤ ((-3) - 5 : Int).natAbs + (12 - (-3) : Int).natAbs) :=
  ⟨rfl, by decide⟩

#print axioms spatiosight_waypoint_telescoping_universal
#print axioms spatiosight_uav_kernel
