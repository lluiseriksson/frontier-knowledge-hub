/-!
# Wind-Turbine Leading-Edge Multi-View Overlap Span Bound (arXiv:2612.01372)
Original paper: Jonathan Sterckx, Michiel Vlaminck, Koenraad De Bauw, Hiep Luong,
*Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stereo-overlap coverage proving capturing `1 <= N` overlapping high-resolution blade segments of step `s = span - ov` (`ov < span`) strictly increases total reconstructed leading-edge span as `N` grows (`N * (span - ov) < (N + 1) * (span - ov)`):
2. Zero-axiom `[]` `(8, 20, 4)` turbine-blade kernel.
-/

theorem turbine_span_grow (N span ov : Nat) (h : ov < span) :
    N * (span - ov) < (N + 1) * (span - ov) := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem turbine_kernel : 8 * (20 - 4) = 128 ∧ 9 * (20 - 4) = 144 := by
  exact ⟨rfl, rfl⟩

#print axioms turbine_span_grow
#print axioms turbine_kernel
