namespace PermanentReadOnceDet

theorem perm_minus_det_twice_odd (e o : Int) :
    (e + o) - (e - o) = 2 * o := by
  have hL : (e + o) - (e - o) = (o + o) + (e + -e) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem perm_two_by_two_minus_det (a b c d : Int) :
    (a * d + b * c) - (a * d - b * c) = 2 * (b * c) :=
  perm_minus_det_twice_odd (a * d) (b * c)

theorem char_two_perm_det_diff_even (e o : Int) :
    (e + o) - (e - o) = o + o := by
  rw [perm_minus_det_twice_odd, Int.two_mul]

theorem ryser_two_by_two_identity (z11 z12 z21 z22 : Int) :
    ((z11 + z12) * (z21 + z22) - z11 * z21 - z12 * z22) = z11 * z22 + z12 * z21 := by
  have hL : (z11 + z12) * (z21 + z22) - z11 * z21 - z12 * z22 =
      (z11 * z22 + z12 * z21) + ((z11 * z21 + -(z11 * z21)) + (z12 * z22 + -(z12 * z22))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem rank_subadditivity_rod_bound (rF sumRanks k B : Nat)
    (h1 : rF <= sumRanks) (h2 : sumRanks <= k * B) :
    rF <= k * B :=
  Nat.le_trans h1 h2

theorem block_product_var_count (b r : Nat) :
    (b + 2 ^ b) * r = b * r + (2 ^ b) * r :=
  Nat.add_mul b (2 ^ b) r

theorem binom_sq_sum_nonneg (b0 b1 b2 : Nat) :
    0 <= b0 * b0 + b1 * b1 + b2 * b2 :=
  Nat.zero_le _

theorem cross_terms_sq_bound (x y : Nat) :
    x * x + y * y <= (x + y) * (x + y) := by
  have h1 : (x + y) * (x + y) = x * x + y * y + (x * y + y * x) := by
    simp only [Nat.add_mul, Nat.mul_add]
    ac_rfl
  rw [h1]
  exact Nat.le_add_right _ _

theorem rank_m_block_power (b r : Nat) :
    2 ^ (b * r) = (2 ^ b) ^ r := by
  rw [Nat.pow_mul]

theorem subset_count_double (m : Nat) :
    2 ^ (m + 1) = 2 * (2 ^ m) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem read_once_column_deg_linear (n : Nat) :
    1 * n = n :=
  Nat.one_mul n

theorem determinant_multilinearity_scale (lam d : Int) :
    lam * d + lam * d = lam * (2 * d) := by
  rw [Int.two_mul, Int.mul_add]

theorem perm_nonneg_matrix_monotone (a b c d : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) (hd : 0 <= d) :
    0 <= a * d + b * c :=
  Int.add_nonneg (Int.mul_nonneg ha hd) (Int.mul_nonneg hb hc)

theorem permanent_transpose_two (a b c d : Int) :
    a * d + b * c = a * d + c * b := by
  rw [Int.mul_comm b c]

theorem b_bound_monotone_degree (B d1sq : Nat) :
    B <= B + d1sq :=
  Nat.le_add_right B d1sq

theorem witness_polynomial_monomials (b r : Nat) (hb : 1 <= b) (hr : 1 <= r) :
    1 <= 2 ^ (b * r) := by
  have _g1 := hb
  have _g2 := hr
  exact Nat.one_le_pow (b * r) 2 (Nat.zero_lt_succ 1)

theorem determinant_zero_column (lam : Int) :
    lam * 0 = 0 :=
  Int.mul_zero lam

theorem rank_degree_cap_min (d s m : Nat) (h1 : d <= s) (h2 : d <= m) :
    d <= s ∧ d <= m :=
  ⟨h1, h2⟩

theorem arithmetic_formula_size_linear (c N : Nat) (hc : 1 <= c) :
    N <= c * N := by
  have h1 := Nat.mul_le_mul_right N hc
  simpa only [Nat.one_mul] using h1

theorem rod_trivial_single_term : (1 : Nat) <= 1 := Nat.le_refl 1

end PermanentReadOnceDet
