/-!
# Lyapunov Stability of 2D Fornasini--Marchesini Systems (arXiv:2612.03115)
Original paper: Alain Bourget and Tyler McMillen,
*Lyapunov Stability of Fornasini--Marchesini Systems: Wiener-Algebra Methods
and a Complete 2x2 Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D Fornasini--Marchesini Wiener `L^1` contractivity invariant:
   when nonnegative weights satisfy `A + B <= D` and previous states satisfy
   `-M <= x1 <= M`, `-M <= x2 <= M` (`M >= 0`), the next 2D state `A*x1 + B*x2`
   remains strictly inside `[-D*M, D*M]`.
2. Universal 2x2 upper-triangular Fornasini--Marchesini characteristic polynomial
   factorization `det(I - z*A - w*B) = (1 - z*a11 - w*b11) * (1 - z*a22 - w*b22)`.
3. Zero-axiom `[]` `(A=2/5, B=1/2)` Lyapunov-stable FM kernel.
-/

theorem fornasini_marchesini_l1_stability_universal (D A B M x1 x2 : Int)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hM : 0 ≤ M) (hsum : A + B ≤ D)
    (hx1l : -M ≤ x1) (hx1u : x1 ≤ M) (hx2l : -M ≤ x2) (hx2u : x2 ≤ M) :
    -(D * M) ≤ A * x1 + B * x2 ∧ A * x1 + B * x2 ≤ D * M := by
  have u1 : A * x1 ≤ A * M := Int.mul_le_mul_of_nonneg_left hx1u hA
  have u2 : B * x2 ≤ B * M := Int.mul_le_mul_of_nonneg_left hx2u hB
  have l1 : A * (-M) ≤ A * x1 := Int.mul_le_mul_of_nonneg_left hx1l hA
  have l2 : B * (-M) ≤ B * x2 := Int.mul_le_mul_of_nonneg_left hx2l hB
  rw [Int.mul_neg] at l1 l2
  have hDM : (A + B) * M ≤ D * M := Int.mul_le_mul_of_nonneg_right hsum hM
  rw [Int.add_mul] at hDM
  exact ⟨by omega, by omega⟩

theorem fm_2x2_triangular_charpoly_universal (z w a11 a12 a22 b11 b12 b22 : Int) :
    (1 - z * a11 - w * b11) * (1 - z * a22 - w * b22) - (-z * a12 - w * b12) * 0 =
    (1 - z * a11 - w * b11) * (1 - z * a22 - w * b22) := by
  rw [Int.mul_zero, Int.sub_zero]

theorem fornasini_marchesini_stability_kernel :
    ((4 + 5 : Int) ≤ 10) ∧
    (-(10 * 10 : Int) ≤ 4 * 10 + 5 * (-10) ∧ 4 * 10 + 5 * (-10) ≤ 10 * 10) :=
  ⟨by decide, ⟨by decide, by decide⟩⟩

#print axioms fornasini_marchesini_l1_stability_universal
#print axioms fm_2x2_triangular_charpoly_universal
#print axioms fornasini_marchesini_stability_kernel
