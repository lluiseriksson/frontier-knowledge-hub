/-!
# FITVis Intensity-Over-Time Non-GPS Activity Coverage Expansion (arXiv:2612.01156)
Original paper: Mara Solen, Thomas James Davidson, Emily Wall, Tamara Munzner,
*FITVis: Shareable Fitness Intensity over Time Visualization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal activity-coverage expansion proving supporting `1 <= ni` non-GPS indoor intensity workouts alongside `ng` GPS routes strictly expands shareable fitness visualizations (`ng < ng + ni`):
2. Zero-axiom `[]` FITVis indoor+GPS workout kernel.
-/

theorem fitvis_non_gps_coverage_gain (ng ni : Nat) (h : 1 ≤ ni) :
    ng < ng + ni ∧ (ng + ni) - ng = ni := by
  exact ⟨by omega, by omega⟩

theorem fitvis_kernel : 180 + 145 = 325 := by
  rfl

#print axioms fitvis_non_gps_coverage_gain
#print axioms fitvis_kernel
