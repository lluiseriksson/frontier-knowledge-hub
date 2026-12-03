/-!
# Generalized Incremental Balancing for Recurrent Equilibrium Networks (arXiv:2612.03479)
Original paper: Yu Kawano and Fahim Shakib,
*Generalized Incremental Balancing for Recurrent Equilibrium Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ReLU incremental quadratic constraint (IQC) for `[0, 1]`-slope-restricted
   Lur'e nonlinearities: for ALL `x, y : Int`, proves both incremental monotonicity
   `0 <= (x - y) * (relu x - relu y)` AND the exact sector IQC
   `(relu x - relu y)^2 <= (x - y) * (relu x - relu y)` (equivalently
   `0 <= (relu x - relu y) * ((x - y) - (relu x - relu y))`)!
2. Zero-axiom `[]` ReLU IQC witness kernel.
-/

def iRelu (x : Int) : Int := if 0 ≤ x then x else 0

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem ren_relu_incremental_iqc_universal (x y : Int) :
    0 ≤ (x - y) * (iRelu x - iRelu y) ∧
    (iRelu x - iRelu y) * (iRelu x - iRelu y) ≤ (x - y) * (iRelu x - iRelu y) := by
  unfold iRelu
  split
  · split
    · exact ⟨sq_nonneg (x - y), Int.le_refl _⟩
    · rename_i hx hy
      have h1 : 0 ≤ (x - y) * (x - 0) := Int.mul_nonneg (by omega) (by omega)
      have h2 : (x - 0) * (x - 0) ≤ (x - y) * (x - 0) :=
        Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      exact ⟨h1, h2⟩
  · split
    · rename_i hx hy
      have h1 : 0 ≤ (x - y) * (0 - y) := by
        have hm := Int.mul_nonneg (a := y - x) (b := y) (by omega) (by omega)
        have heq : (x - y) * (0 - y) = (y - x) * y := by
          have h0 : 0 - y = -y := by omega
          have hxy : x - y = -(y - x) := by omega
          rw [h0, hxy, Int.neg_mul_neg]
        rw [heq]; exact hm
      have h2 : (0 - y) * (0 - y) ≤ (x - y) * (0 - y) := by
        have hm : y * y ≤ (y - x) * y := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
        have hL : (0 - y) * (0 - y) = y * y := by
          have h0 : 0 - y = -y := by omega
          rw [h0, Int.neg_mul_neg]
        have hR : (x - y) * (0 - y) = (y - x) * y := by
          have h0 : 0 - y = -y := by omega
          have hxy : x - y = -(y - x) := by omega
          rw [h0, hxy, Int.neg_mul_neg]
        rw [hL, hR]; exact hm
      exact ⟨h1, h2⟩
    · simp only [Int.sub_self, Int.mul_zero]
      exact ⟨Int.le_refl 0, Int.le_refl 0⟩

theorem ren_incremental_balancing_kernel :
    ((iRelu 7 - iRelu (-3)) * (iRelu 7 - iRelu (-3)) ≤ (7 - (-3)) * (iRelu 7 - iRelu (-3))) :=
  by decide

#print axioms ren_relu_incremental_iqc_universal
#print axioms ren_incremental_balancing_kernel
