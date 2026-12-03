/-!
# `AfterMath` Action-Conditioned 3D World Motion: Squared-Displacement Zero-Iff Law (arXiv:2612.04328)
Original paper: Suyu Ye, Yash Jangir, Tianmin Shu, and Homanga Bharadhwaj,
*AfterMath: Predicting 3D World Motion from Human and Robot Actions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Euclidean-square displacement theorem (`d² = dx² + dy² + dz²`):
   proves non-negativity `0 ≤ dx² + dy² + dz²` AND exact static-scene characterization
   `dx² + dy² + dz² = 0 ↔ dx = 0 ∧ dy = 0 ∧ dz = 0`!
2. Zero-axiom `[]` `((0,0,0) -> 0; (1, 2, -2) -> 9 > 0)` kernel.
-/

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -a := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

theorem aftermath_3d_displacement_zero_iff_universal (dx dy dz : Int) :
    0 ≤ dx * dx + dy * dy + dz * dz ∧
    (dx * dx + dy * dy + dz * dz = 0 ↔ dx = 0 ∧ dy = 0 ∧ dz = 0) := by
  have hx := int_sq_nonneg dx
  have hy := int_sq_nonneg dy
  have hz := int_sq_nonneg dz
  refine ⟨by omega, ⟨fun h0 => ?_, fun ⟨h1, h2, h3⟩ => by rw [h1, h2, h3]; rfl⟩⟩
  have hdx : dx * dx = 0 := by omega
  have hdy : dy * dy = 0 := by omega
  have hdz : dz * dz = 0 := by omega
  have rx : dx = 0 := by rcases Int.mul_eq_zero.mp hdx with h | h <;> exact h
  have ry : dy = 0 := by rcases Int.mul_eq_zero.mp hdy with h | h <;> exact h
  have rz : dz = 0 := by rcases Int.mul_eq_zero.mp hdz with h | h <;> exact h
  exact ⟨rx, ry, rz⟩

theorem aftermath_3d_disp_kernel :
    ((0 * 0 + 0 * 0 + 0 * 0 : Int) = 0) ∧ (0 < (1 * 1 + 2 * 2 + (-2) * (-2) : Int)) :=
  ⟨rfl, by decide⟩

#print axioms aftermath_3d_displacement_zero_iff_universal
#print axioms aftermath_3d_disp_kernel
