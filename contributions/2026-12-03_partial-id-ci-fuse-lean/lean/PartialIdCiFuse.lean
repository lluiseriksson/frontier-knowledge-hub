/-!
# Combining Confidence Intervals for Partially Identified Causal Effects (arXiv:2612.04164)
Original paper: Guruvignesh Balaji and Brieuc Lehmann,
*Combining Confidence Intervals Across Data Sources for Partially Identified Causal Effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-source partial-identification intersection-tightening theorem:
   for two consistent source identified intervals `[l1, u1]` and `[l2, u2]`, proves
   the combined identified interval `[max l1 l2, min u1 u2]` contains every true causal
   effect `theta` lying in both intervals AND has width `min u1 u2 - max l1 l2` bounded
   above by BOTH single-source widths `u1 - l1` and `u2 - l2`!
2. Zero-axiom `[]` `([1/5, 4/5] ∩ [2/5, 9/10] = [2/5, 4/5], width 2/5 < 3/5 & 1/2)` kernel.
-/

theorem partial_id_intersection_tightens_width_universal (l1 u1 l2 u2 theta : Int)
    (ht1 : l1 ≤ theta) (hu1 : theta ≤ u1) (ht2 : l2 ≤ theta) (hu2 : theta ≤ u2) :
    max l1 l2 ≤ theta ∧ theta ≤ min u1 u2 ∧
    min u1 u2 - max l1 l2 ≤ u1 - l1 ∧
    min u1 u2 - max l1 l2 ≤ u2 - l2 := by
  have hl1 : l1 ≤ max l1 l2 := Int.le_max_left l1 l2
  have hl2 : l2 ≤ max l1 l2 := Int.le_max_right l1 l2
  have hru1 : min u1 u2 ≤ u1 := Int.min_le_left u1 u2
  have hru2 : min u1 u2 ≤ u2 := Int.min_le_right u1 u2
  exact ⟨Int.max_le.mpr ⟨ht1, ht2⟩, Int.le_min.mpr ⟨hu1, hu2⟩, by omega, by omega⟩

theorem partial_id_ci_fuse_kernel :
    (min (8 : Int) 9 - max 2 4 = 4) ∧ ((4 : Int) < 8 - 2) ∧ ((4 : Int) < 9 - 4) :=
  ⟨rfl, by decide, by decide⟩

#print axioms partial_id_intersection_tightens_width_universal
#print axioms partial_id_ci_fuse_kernel
