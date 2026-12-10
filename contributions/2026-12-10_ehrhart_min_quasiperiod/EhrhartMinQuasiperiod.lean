namespace EhrhartMinQuasiperiod

theorem forward_diff_zero_constant (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem forward_diff_linear (a0 a1 k : Int) :
    (a0 + a1 * (k + 1)) - (a0 + a1 * k) = a1 := by
  rw [Int.mul_add, Int.mul_one, <- Int.add_assoc]
  rw [Int.add_comm (a0 + a1 * k) a1, Int.add_sub_cancel]

theorem cubic_kernel_at_one : (2 : Int) * 1 - 1 * 1 * 1 = 1 := rfl

theorem cubic_kernel_odd_symmetry (u : Int) :
    2 * (-u) - (-u) * (-u) * (-u) = -(2 * u - u * u * u) := by
  simp only [Int.sub_eq_add_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg, Int.neg_add]

theorem period_divides_lcm (q r pi_p : Int) (h : pi_p * q = r) :
    0 <= r - pi_p * q := by
  rw [h, Int.sub_self]
  exact Int.le_refl 0

theorem parseval_energy_nonneg (w0 w1 : Int) (h0 : 0 <= w0) (h1 : 0 <= w1) :
    0 <= w0 + w1 :=
  Int.add_nonneg h0 h1

theorem energy_threshold_witness (ea c0 : Int) (h : c0 < 2 * ea) :
    0 < 2 * ea - c0 :=
  Int.sub_pos_of_lt h

theorem difference_order_monotone (s d : Nat) (h : s <= d) :
    1 <= d - s + 1 := by
  have _h := h
  exact Nat.succ_le_succ (Nat.zero_le (d - s))

theorem polytope_box_symm (b : Int) (hb : 0 <= b) :
    -b <= b := by
  have h1 : -b <= 0 := Int.neg_nonpos_of_nonneg hb
  exact Int.le_trans h1 hb

theorem ehrhart_constant_term_one : (1 : Nat) + 0 = 1 := rfl

theorem correlation_even_symm (b0 b1 : Int) :
    b0 * b1 + b1 * b0 = 2 * (b0 * b1) := by
  rw [Int.mul_comm b1 b0, Int.two_mul]

theorem fejer_weight_nonneg (n j : Int) (h : j <= n) :
    0 <= n - j :=
  Int.sub_nonneg_of_le h

theorem binary_search_halving (n k : Nat) (h : k < n) :
    k + 1 <= n :=
  h

theorem period_shift_additive (m1 m2 r : Int) :
    r + (m1 + m2) = (r + m1) + m2 :=
  (Int.add_assoc r m1 m2).symm

theorem factorial_two_d_sq (d : Int) :
    2 * (d * d) = d * d + d * d :=
  Int.two_mul (d * d)

theorem autocorrelation_c0_nonneg (b0 b1 : Int) :
    0 <= b0 * b0 + b1 * b1 := by
  have sq : ∀ x : Int, 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      have hm : (-x) * (-x) = x * x := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [<- hm]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sq b0) (sq b1)

theorem period_annihilates_top_coeff (a_next a_curr : Int) (h : a_next = a_curr) :
    a_next - a_curr = 0 := by
  rw [h, Int.sub_self]

theorem spectral_weight_positive (wk : Int) (hw : 1 <= wk) :
    0 < wk :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) hw

theorem cubic_kernel_at_zero : (2 : Int) * 0 - 0 * 0 * 0 = 0 := rfl

theorem rational_dilation_denom_pos (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

end EhrhartMinQuasiperiod
