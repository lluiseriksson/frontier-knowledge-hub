namespace PreconditionedMomentumReg

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem one_minus_nu_square_identity (a : Int) :
    a * a - (2 * a - 1) = (a - 1) * (a - 1) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  rw [Int.two_mul a]
  simp only [Int.neg_add, Int.neg_neg]
  have g : a * a + (-a + -a + 1) = a * a + -a + (-a + 1) := by ac_rfl
  exact g

theorem excess_risk_term_nonneg (lam d : Int) (hl : 0 <= lam) :
    0 <= lam * (d * d) :=
  Int.mul_nonneg hl (sq_nonneg d)

theorem spectrum_monotone_chain (l1 l2 l3 : Int)
    (h1 : l3 <= l2) (h2 : l2 <= l1) :
    l3 <= l1 :=
  Int.le_trans h1 h2

theorem sample_threshold_positive (n_s : Nat) (h : 1 <= n_s) :
    0 < n_s :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h

theorem preconditioner_tail_cap (r d : Nat) (h : 2 * r <= d) :
    r <= d :=
  Nat.le_trans (by
    rw [Nat.two_mul r]
    exact Nat.le_add_right r r) h

theorem minimax_term_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem bounded_kurtosis_trace (k4 tr_ha : Int)
    (hk : 0 <= k4) (ht : 0 <= tr_ha) :
    0 <= k4 * tr_ha :=
  Int.mul_nonneg hk ht

theorem spectral_envelope_sandwich (c_lo c_hi inv_ia lam : Int)
    (h1 : c_lo * inv_ia <= lam) (h2 : lam <= c_hi * inv_ia) :
    c_lo * inv_ia <= c_hi * inv_ia :=
  Int.le_trans h1 h2

theorem source_regularity_exponent_pos (a : Int) (ha : 1 < a) :
    0 < a - 1 :=
  Int.sub_pos_of_lt ha

theorem nu_numerator_pos (a : Int) (ha : 1 <= a) :
    0 < 2 * a - 1 := by
  have h2 : 2 <= 2 * a := by
    have hmul := Int.mul_le_mul_of_nonneg_left ha (Int.le.intro 2 rfl : (0 : Int) <= 2)
    rw [Int.mul_one] at hmul
    exact hmul
  exact Int.sub_pos_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (1 : Int) < 2) h2)

theorem zero_excess_at_optimum (lam w : Int) :
    lam * ((w - w) * (w - w)) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem eigenvalue_pos_chain (lam : Int) (hl : 0 < lam) :
    0 < 2 * lam :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hl

theorem effective_sample_size_le (nbar n : Int) (h : nbar <= n) :
    0 <= n - nbar :=
  Int.sub_nonneg_of_le h

theorem momentum_step_conservation (w1 w0 v : Int) (h : w1 - w0 = v) :
    w1 = v + w0 := by
  rw [<- h, Int.sub_add_cancel]

theorem sgd_bias_variance_split (bias var tot : Int) (h : bias + var <= tot) :
    0 <= tot - (bias + var) :=
  Int.sub_nonneg_of_le h

theorem dimension_count_pos (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

theorem preconditioned_condition_num (k1 k2 : Int) (h : k2 <= k1) :
    0 <= k1 - k2 :=
  Int.sub_nonneg_of_le h

theorem risk_difference_symm (w1 w2 : Int) :
    (w1 - w2) * (w1 - w2) = (w2 - w1) * (w2 - w1) := by
  have hflip : w1 - w2 = -(w2 - w1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm w1 (-w2)
  rw [hflip]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem ridge_regularization_pos (alp lam : Int) (ha : 0 < alp) (hl : 0 <= lam) :
    0 < alp + lam :=
  Int.lt_of_lt_of_le ha (Int.le_add_of_nonneg_right hl)

theorem high_dim_noise_floor_nonneg (sig : Int) :
    0 <= sig * sig :=
  sq_nonneg sig

end PreconditionedMomentumReg
