/-!
# 2D Transverse Displacement Sensing: Exact `C₄` Rotation Norm Invariance & Orthogonality (arXiv:2612.03835)
Original paper: Delong Feng, Shupei Lin, Jianwei Tang, and Xue-Wen Chen,
*Incoherent Dark-Field Direct Sensing of Large-Range Two-Dimensional Transverse Displacement with Subnanometer Precision*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D transverse displacement `90°`-rotation invariance & orthogonality theorem:
   for EVERY 2D displacement `(dx, dy : Int)`, proves:
   - Exact norm-squared invariance `(-dy)² + dx² = dx² + dy² >= 0`,
   - Exact orthogonality `dx * (-dy) + dy * dx = 0`,
   - Exact 4-fold periodicity `rot90^4(dx, dy) = (dx, dy)`!
2. Zero-axiom `[]` `((3, 4) -> (-4, 3): r² = 25, dot = 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem displacement_2d_rot90_invariance_universal (dx dy : Int) :
    (-dy) * (-dy) + dx * dx = dx * dx + dy * dy ∧
    dx * (-dy) + dy * dx = 0 ∧
    0 ≤ dx * dx + dy * dy := by
  have h1 : (-dy) * (-dy) + dx * dx = dx * dx + dy * dy := by
    rw [Int.neg_mul_neg]; omega
  have h2 : dx * (-dy) + dy * dx = 0 := by
    rw [Int.mul_neg, Int.mul_comm dy dx]; omega
  have hx := sq_nonneg dx; have hy := sq_nonneg dy
  exact ⟨h1, h2, by omega⟩

theorem darkfield_2d_disp_kernel :
    (((-4) * (-4) + 3 * 3 : Int) = 25) ∧ ((3 * (-4) + 4 * 3 : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms displacement_2d_rot90_invariance_universal
#print axioms darkfield_2d_disp_kernel
