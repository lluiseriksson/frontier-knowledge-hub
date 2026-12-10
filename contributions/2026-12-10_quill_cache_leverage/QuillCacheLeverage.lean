namespace QuillCacheLeverage

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem ridge_leverage_complement (h_s lam_inv : Int)
    (h : h_s + lam_inv = 1) :
    1 - lam_inv = h_s := by
  rw [<- h, Int.add_sub_cancel]

theorem schur_complement_gram_det (a b d : Int) :
    a * d - b * b <= a * d := by
  rw [Int.sub_eq_add_neg]
  have hl := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (sq_nonneg b)) (a * d)
  rw [Int.add_zero] at hl
  exact hl

theorem readout_leverage_bound (wi z vi2 : Int)
    (hw : 0 <= wi) (hz : wi <= z) (hv : 0 <= vi2) :
    wi * wi * vi2 <= z * z * vi2 := by
  have h1 : wi * wi <= z * wi := Int.mul_le_mul_of_nonneg_right hz hw
  have hz0 : 0 <= z := Int.le_trans hw hz
  have h2 : z * wi <= z * z := Int.mul_le_mul_of_nonneg_left hz hz0
  exact Int.mul_le_mul_of_nonneg_right (Int.le_trans h1 h2) hv

theorem leave_one_out_residual_nonneg (w r1 r2 : Int) (hw : 0 <= w) :
    0 <= w * (r1 * r1 + r2 * r2) :=
  Int.mul_nonneg hw (Int.add_nonneg (sq_nonneg r1) (sq_nonneg r2))

theorem capkv_score_monotone (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem orthogonal_projection_pythagoras (v_par v_perp : Int) :
    v_perp * v_perp <= v_par * v_par + v_perp * v_perp :=
  Int.le_add_of_nonneg_left (sq_nonneg v_par)

theorem softmax_weight_sum_pos (w z : Int) (hw : 0 < w) (hz : 0 <= z) :
    0 < w + z :=
  Int.lt_of_lt_of_le hw (Int.le_add_of_nonneg_right hz)

theorem ridge_regularization_pos (lam : Int) (hl : 0 < lam) :
    0 < lam + 1 :=
  Int.add_pos hl (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem kv_cache_budget_partition (kept evict total : Nat)
    (h : kept + evict = total) :
    total - kept = evict := by
  rw [<- h, Nat.add_comm, Nat.add_sub_cancel]

theorem chunk_support_growth (s_old c : Nat) :
    s_old <= s_old + c :=
  Nat.le_add_right s_old c

theorem product_kernel_factor_comm (v k : Int) :
    v * k = k * v :=
  Int.mul_comm v k

theorem attention_head_dim_pos (d : Nat) (hd : 1 <= d) :
    0 < d :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hd

theorem gram_symmetry_offdiag (h12 h21 : Int) (h : h12 = h21) :
    h12 - h21 = 0 := by
  rw [h, Int.sub_self]

theorem atypicality_zero_collinear (v g : Int) (h : v = g) :
    (v - g) * (v - g) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem leverage_diagonal_unit_bound (s : Int) (h0 : 0 <= s) (h1 : s <= 1) :
    0 <= 1 - s := by
  have _h0 := h0
  exact Int.sub_nonneg_of_le h1

theorem sequence_context_length_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem value_norm_nonneg (v1 v2 : Int) :
    0 <= v1 * v1 + v2 * v2 :=
  Int.add_nonneg (sq_nonneg v1) (sq_nonneg v2)

theorem eviction_rank_invariant (a b c : Int) :
    a + (b + c) = (a + b) + c :=
  (Int.add_assoc a b c).symm

theorem query_expectation_linearity (w1 w2 q : Int) :
    (w1 + w2) * q = w1 * q + w2 * q :=
  Int.add_mul w1 w2 q

theorem restricted_readout_weight_pos (w : Int) (hw : 0 < w) :
    0 < 2 * w :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hw

end QuillCacheLeverage
