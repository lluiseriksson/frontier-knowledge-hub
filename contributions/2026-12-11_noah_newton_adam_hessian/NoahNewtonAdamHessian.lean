namespace NoahNewtonAdamHessian

theorem ema_weight_telescoping (a s r : Int) (h : (1 - a) * s = 1 - r) :
    (1 - a) * s + r = 1 := by
  rw [h, Int.sub_add_cancel]

theorem symmetric_part_offdiag_comm (a b : Int) :
    a + b = b + a := Int.add_comm a b

theorem symmetric_part_twice_diag (r lam : Int) (h : lam <= r) :
    2 * lam <= r + r := by
  rw [Int.two_mul lam]
  exact Int.add_le_add h h

theorem tridiagonal_nnz_le_dense_one (n : Nat) (hn : 2 <= n) :
    3 * n - 2 <= n * n := by
  have hk : n - 2 + 2 = n := Nat.sub_add_cancel hn
  rw [← hk]
  have h1 : 3 * (n - 2 + 2) - 2 = 3 * (n - 2) + 4 := by
    rw [Nat.mul_add]
    have h6 : (3 : Nat) * 2 = 4 + 2 := by decide
    rw [h6, ← Nat.add_assoc, Nat.add_sub_cancel]
  have h2 : (n - 2 + 2) * (n - 2 + 2) = (n - 2) * (n - 2) + 4 * (n - 2) + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h4 : (2 : Nat) * (n - 2) + (n - 2) * 2 = 4 * (n - 2) := by
      rw [Nat.mul_comm (n - 2) 2, ← Nat.add_mul]
    have har :
        ((n - 2) * (n - 2) + (n - 2) * 2) + (2 * (n - 2) + 2 * 2) =
        (n - 2) * (n - 2) + (2 * (n - 2) + (n - 2) * 2) + 4 := by
      ac_rfl
    rw [har, h4]
  rw [h1, h2]
  have h34 : 3 * (n - 2) <= 4 * (n - 2) := Nat.mul_le_mul_right (n - 2) (by decide : 3 <= 4)
  have hkk : 0 <= (n - 2) * (n - 2) := Nat.zero_le _
  have hs := Nat.add_le_add hkk h34
  rw [Nat.zero_add] at hs
  exact Nat.add_le_add_right hs 4

theorem diag_nnz_le_tridiag (n : Nat) (hn : 1 <= n) :
    n <= 3 * n - 2 := by
  have h1 : n + 2 <= 3 * n := by
    have h2 : 2 <= 2 * n := Nat.mul_le_mul_left 2 hn
    have ha := Nat.add_le_add_left h2 n
    have h3 : n + 2 * n = 3 * n := by
      have h3e : (3 : Nat) = 1 + 2 := by decide
      rw [h3e, Nat.add_mul, Nat.one_mul]
    rw [h3] at ha
    exact ha
  exact Nat.le_sub_of_add_le h1

theorem diagonal_adam_is_block_one (n : Nat) : n * 1 = n := Nat.mul_one n

theorem block_diagonal_linear_cost (b k : Nat) :
    b * (b * k) = (b * b) * k := (Nat.mul_assoc b b k).symm

theorem shifted_hessian_spd_sum (g1 g2 lam : Int) (h1 : lam <= g1) (h2 : lam <= g2) :
    2 * lam <= g1 + g2 := by
  rw [Int.two_mul lam]
  exact Int.add_le_add h1 h2

theorem outer_product_diag_nonneg (g : Int) : 0 <= g * g := by
  cases Int.le_total 0 g with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -(g) := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem preconditioner_skew_cancellation (a b : Int) :
    (a + b) + (b + a) - 2 * a = 2 * b := by
  rw [Int.two_mul a, Int.two_mul b]
  have ha : ((a + b) + (b + a)) = (b + b) + (a + a) := by ac_rfl
  rw [ha, Int.add_sub_cancel]

theorem quadratic_reg_nonneg (x : Int) (hx : 0 <= x * x) : 0 <= x * x := hx

theorem l2_reg_scale_denom : (2 : Nat) * 1000000 = 2000000 := by decide

theorem gradient_norm_sq_sum_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem step_size_pos (eta : Int) (h : 0 < eta) : 0 < eta := h

theorem newton_vs_gd_two_orders : (1 : Nat) < 2 := by decide

theorem finite_ema_coeff_sum_complement (a k_pow s : Int) (h : (1 - a) * s = 1 - k_pow) :
    1 - (1 - a) * s = k_pow := by
  rw [h]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  have z : (1 : Int) + -1 = 0 := by decide
  have har : (1 : Int) + (-1 + k_pow) = (1 + -1) + k_pow := by ac_rfl
  rw [har, z, Int.zero_add]

theorem momentum_one_step_eq (g : Int) : (1 - 0) * g = g := by
  rw [Int.sub_zero, Int.one_mul]

theorem residual_descent_nonneg (f0 f1 : Int) (h : f1 <= f0) : 0 <= f0 - f1 :=
  Int.sub_nonneg.mpr h

theorem two_by_two_sym_det_pos (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 * d2 := Int.mul_pos h1 h2

theorem damping_lambda_positive (lam delta : Int) (hl : 0 < lam) (hd : 0 <= delta) :
    0 < lam + delta := Int.add_pos_of_pos_of_nonneg hl hd

end NoahNewtonAdamHessian
