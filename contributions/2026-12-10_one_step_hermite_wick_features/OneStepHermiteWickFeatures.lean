namespace OneStepHermiteWickFeatures

theorem hermite_deg2_variance_shift (z t0 t1 : Int) :
    (z * z - t1 * t1) - (z * z - t0 * t0) = t0 * t0 - t1 * t1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hz : z * z + -(z * z) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (z * z + -(t1 * t1)) + (-(z * z) + t0 * t0) =
      (z * z + -(z * z)) + (t0 * t0 + -(t1 * t1)) := by ac_rfl
  rw [har, hz, Int.zero_add, ← Int.sub_eq_add_neg]

theorem hermite_deg3_variance_shift (z t0 t1 : Int) :
    (z * z * z - 3 * (t1 * t1) * z) - (z * z * z - 3 * (t0 * t0) * z) =
      3 * (t0 * t0 - t1 * t1) * z := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hz : z * z * z + -(z * z * z) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (z * z * z + -(3 * (t1 * t1) * z)) + (-(z * z * z) + 3 * (t0 * t0) * z) =
      (z * z * z + -(z * z * z)) + (3 * (t0 * t0) * z + -(3 * (t1 * t1) * z)) := by ac_rfl
  rw [har, hz, Int.zero_add, ← Int.sub_eq_add_neg]
  rw [Int.mul_sub 3, Int.sub_mul]

theorem hadamard_entry_bound (a amax b : Int) (ha : a * a <= amax * amax) :
    a * a * (b * b) <= amax * amax * (b * b) := by
  have hb : 0 <= b * b := match Int.le_total 0 b with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg b b]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_le_mul_of_nonneg_right ha hb

theorem weight_decay_contraction_sq (c d : Int) (h0 : 0 <= c) (hc : c < d) :
    c * c < d * d := by
  have h1 : c * c <= c * d := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hc) h0
  have hd : 0 < d := Int.lt_of_le_of_lt h0 hc
  have h2 : c * d < d * d := Int.mul_lt_mul_of_pos_right hc hd
  exact Int.lt_of_le_of_lt h1 h2

theorem mup_kappa_zero_boundary : (0 : Int) + 0 = 0 := rfl

theorem sample_variance_shift_pos : (25 : Nat) - 9 = 16 := rfl

theorem wick_product_degree_drop : (2 : Nat) - 2 = 0 := rfl

theorem rank_one_outer_mul_comm (u v : Int) : u * v = v * u := Int.mul_comm u v

theorem anisotropic_bulk_eigen_pos (lmin lmax : Int) (h0 : 0 < lmin) (h : lmin <= lmax) :
    0 < lmax :=
  Int.lt_of_lt_of_le h0 h

theorem spectral_decay_monotone (l1 l2 : Int) (h : l2 <= l1) : 0 <= l1 - l2 :=
  Int.sub_nonneg.mpr h

theorem hermite_truncation_remainder_nonneg (r : Int) :
    0 <= r * r :=
  match Int.le_total 0 r with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg r r]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem one_step_feature_matrix_rank_sum (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem mean_field_vs_ntk_scaling (a b : Nat) (h : a < b) : a + 1 <= b := h

theorem ntk_proportional_regime_pos (n d : Nat) (hn : 0 < n) (hd : 0 < d) :
    0 < n * d :=
  Nat.mul_pos hn hd

theorem preactivation_variance_nonneg (w s : Int) (hs : 0 <= s) :
    0 <= w * w * s := by
  have hw : 0 <= w * w := match Int.le_total 0 w with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg w w]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg hw hs

theorem hermite_degree_bound_positive (j : Nat) : 0 < j + 1 := Nat.succ_pos j

theorem constant_shift_sqrt_n_scale (c : Int) (hc : 0 < c) : 0 < c * 1 := by
  rw [Int.mul_one]
  exact hc

theorem spike_power_degree_additive (j1 j2 : Nat) : j1 <= j1 + j2 :=
  Nat.le_add_right j1 j2

theorem factorial_coeff_three : (1 : Nat) * 2 * 3 = 6 := rfl

theorem cross_gram_bound_nonneg (x y n : Int) (hx : 0 <= x) (hy : 0 <= y) (hn : 0 <= n) :
    0 <= x * y * n :=
  Int.mul_nonneg (Int.mul_nonneg hx hy) hn

end OneStepHermiteWickFeatures
