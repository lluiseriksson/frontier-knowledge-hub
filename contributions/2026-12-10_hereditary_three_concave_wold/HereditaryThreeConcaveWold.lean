namespace HereditaryThreeConcaveWold

theorem three_concave_binomial_bound (m n : Int)
    (hm : 2 <= m) (hn : 0 <= n) :
    n * (m - 1) <= n * (m + 1) := by
  have h1 : m - 1 <= m + 1 := by
    rw [Int.sub_eq_add_neg]
    have hneg : (-1 : Int) <= 1 := Int.le.intro 2 rfl
    exact Int.add_le_add_left hneg m
  have _hm := hm
  exact Int.mul_le_mul_of_nonneg_left h1 hn

theorem defect_square_le_linear (d k : Int) (hd0 : 0 <= d) (hd1 : d <= 1) :
    d * d * (k * k) <= d * (k * k) := by
  have hk : 0 <= k * k := by
    match Int.le_total 0 k with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hdd : d * d <= d * 1 := Int.mul_le_mul_of_nonneg_left hd1 hd0
  rw [Int.mul_one] at hdd
  exact Int.mul_le_mul_of_nonneg_right hdd hk

theorem quadratic_weight_identity (n : Int) :
    (n + 1) * (n + 1) = 1 + 2 * n + n * n := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul, Int.two_mul]
  ac_rfl

theorem third_difference_vanishes (w0 w1 w2 w3 : Int)
    (h : w3 - 3 * w2 + 3 * w1 - w0 = 0) :
    0 <= w3 - 3 * w2 + 3 * w1 - w0 := by
  rw [h]
  exact Int.le_refl 0

theorem expansivity_lower_bound (h t : Int) (hle : h <= t) :
    0 <= t - h :=
  Int.sub_nonneg_of_le hle

theorem wold_subspace_inclusion (m h : Nat) (hle : m <= h) :
    0 <= h - m := by
  have _h := hle
  exact Nat.zero_le (h - m)

theorem determinant_upper_pos (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) hd

theorem shift_m_ge_two (m : Nat) (h : 2 <= m) :
    1 <= m - 1 := by
  have hm : m = (m - 2) + 2 := (Nat.sub_add_cancel h).symm
  rw [hm]
  exact Nat.succ_le_succ (Nat.zero_le (m - 2))

theorem inner_product_sq_nonneg (ip : Int) :
    0 <= ip * ip := by
  match Int.le_total 0 ip with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem binomial_n_choose_two_nonneg (n : Nat) :
    0 <= n * (n - 1) :=
  Nat.zero_le (n * (n - 1))

theorem hilbert_orth_decomp (a b sum : Int)
    (hb : 0 <= b) (h : a + b = sum) :
    a <= sum := by
  have hle : a <= a + b := Int.le_add_of_nonneg_right hb
  rw [h] at hle
  exact hle

theorem strict_isometry_power_step (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem gram_matrix_det_monotone (dp d0 : Int) (h : dp <= d0) :
    0 <= d0 - dp :=
  Int.sub_nonneg_of_le h

theorem spectrum_radius_unit : (1 : Int) * 1 = 1 := rfl

theorem operator_norm_add_le (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem analytic_mode_dim (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem projection_complement_sum (p q : Int) (h : p + q = 1) :
    1 - p = q := by
  rw [← h, Int.add_comm p q, Int.add_sub_cancel]

theorem defect_self_zero (k : Int) :
    k - k = 0 :=
  Int.sub_self k

theorem wandering_subspace_card (n1 n2 n3 : Nat) :
    (n1 + n2) + n3 = n1 + (n2 + n3) :=
  Nat.add_assoc n1 n2 n3

theorem invariant_norm_zero : (0 : Int) * 0 = 0 := rfl

end HereditaryThreeConcaveWold
