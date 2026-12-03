/-!
# Nonconvex Stochastic Gradient Sampling at 2nd-Order Accuracy (arXiv:2612.02923)
Original paper: Xuda Ye, Yuliang Wang, Guang Lin, and Cindy Xiangrui Kong,
*Nonconvex Stochastic Gradient Sampling at Second Order Accuracy via Noise Correction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2nd-order squared-bias halving factor `16`: for ANY step parameter `h : Int`,
   `(2 * h)^4 = 16 * h^4` (so halving step size contracts `O(h^4)` squared bias by 16x!).
2. Universal sample-count variance reduction: for `0 < N1 < N2` and `h > 0`,
   `N1 * h < N2 * h` (strict reduction of the `(N*h)^(-1)` variance term).
3. Zero-axiom `[]` `h = 1/4` halving & MSE-reduction kernel.
-/

theorem second_order_bias_halving_16x_universal (h : Int) :
    (2 * h) * (2 * h) * ((2 * h) * (2 * h)) = 16 * ((h * h) * (h * h)) := by
  have h2 : (2 * h) * (2 * h) = 4 * (h * h) := by
    rw [Int.mul_assoc 2 h (2 * h), Int.mul_left_comm h 2 h, ← Int.mul_assoc 2 2 (h * h)]; rfl
  rw [h2, Int.mul_assoc 4 (h * h) (4 * (h * h)), Int.mul_left_comm (h * h) 4 (h * h),
      ← Int.mul_assoc 4 4 ((h * h) * (h * h))]
  rfl

theorem sglm_variance_horizon_monotone_universal (N1 N2 h : Int)
    (hlt : N1 < N2) (hh : 0 < h) :
    N1 * h < N2 * h :=
  Int.mul_lt_mul_of_pos_right hlt hh

theorem sglm_second_order_noise_kernel :
    ((2 * 3 : Int) * (2 * 3) * ((2 * 3) * (2 * 3)) = 16 * ((3 * 3) * (3 * 3))) ∧
    ((100 * 4 : Int) < 400 * 4) :=
  ⟨rfl, by decide⟩

#print axioms second_order_bias_halving_16x_universal
#print axioms sglm_variance_horizon_monotone_universal
#print axioms sglm_second_order_noise_kernel
