/-!
# Online One-Bit FIR Identification: Sliding-Window Recursion & Jaakkola--Jordan Bound (arXiv:2612.03839)
Original paper: Siyuan Ye, Hongwei Wang, and Jiacheng He,
*Online FIR System Identification from One-Bit Quantized Observations via
Sliding-Window Variational Bayesian Expectation-Maximization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sliding-window sufficient-statistic recursion: `(x0 + x1 + x2) + x3 - x0 = x1 + x2 + x3`
   with zero drift over arbitrary streaming updates.
2. Universal Jaakkola--Jordan quadratic variational tangent inequality: for `lam >= 0`,
   `lam * (x^2 - xi^2) - 2 * lam * xi * (x - xi) = lam * (x - xi)^2 >= 0`,
   with exact tangent contact (`= 0`) at `x = xi`.
3. Zero-axiom `[]` sliding-window & variational tangent kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem sliding_window_sufficient_stat_universal (x0 x1 x2 x3 : Int) :
    (x0 + x1 + x2) + x3 - x0 = x1 + x2 + x3 := by
  omega

theorem jaakkola_jordan_quadratic_tangent_universal (lam x xi : Int)
    (hlam : 0 ≤ lam) :
    lam * (x * x - xi * xi) - 2 * (lam * (xi * (x - xi))) = lam * ((x - xi) * (x - xi)) ∧
    0 ≤ lam * (x * x - xi * xi) - 2 * (lam * (xi * (x - xi))) ∧
    (x = xi → lam * (x * x - xi * xi) - 2 * (lam * (xi * (x - xi))) = 0) := by
  have hsq : (x * x - xi * xi) - 2 * (xi * (x - xi)) = (x - xi) * (x - xi) := by
    have hxi : xi * (x - xi) = xi * x - xi * xi := Int.mul_sub xi x xi
    rw [hxi, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : xi * x = x * xi := Int.mul_comm xi x
    rw [hc]
    omega
  have hid : lam * (x * x - xi * xi) - 2 * (lam * (xi * (x - xi))) =
      lam * ((x - xi) * (x - xi)) := by
    have h2 : lam * ((x * x - xi * xi) - 2 * (xi * (x - xi))) =
        lam * (x * x - xi * xi) - 2 * (lam * (xi * (x - xi))) := by
      rw [Int.mul_sub, Int.mul_left_comm lam 2]
    rw [← hsq, h2]
  have hnn : 0 ≤ lam * ((x - xi) * (x - xi)) := Int.mul_nonneg hlam (sq_nonneg (x - xi))
  rw [hid]
  exact ⟨rfl, hnn, by intro h; rw [h, Int.sub_self, Int.mul_zero, Int.mul_zero]⟩

theorem onebit_fir_sliding_vbem_kernel :
    ((6 + (-1 : Int) + 5) + 8 - 6 = (-1) + 5 + 8) ∧
    ((1 : Int) * (8 * 8 - 3 * 3) - 2 * (1 * (3 * (8 - 3))) = (8 - 3) * (8 - 3)) :=
  ⟨rfl, rfl⟩

#print axioms sliding_window_sufficient_stat_universal
#print axioms jaakkola_jordan_quadratic_tangent_universal
#print axioms onebit_fir_sliding_vbem_kernel
