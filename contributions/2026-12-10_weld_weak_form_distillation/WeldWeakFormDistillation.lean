namespace WeldWeakFormDistillation

theorem snr_feature_strict_upper (q : Int) :
    q < 1 + q := by
  have h1 : (0 : Int) < 1 := Int.le.intro 0 rfl
  have hsum : 0 + q < 1 + q := Int.add_lt_add_right h1 q
  rw [Int.zero_add] at hsum
  exact hsum

theorem snr_feature_gap_one (q : Int) :
    (1 + q) - q = 1 :=
  Int.add_sub_cancel 1 q

theorem eb_shrinkage_denom_pos (tau sigma : Int) (ht : 0 < tau) (hs : 0 <= sigma) :
    0 < tau + sigma :=
  Int.lt_of_lt_of_le ht (Int.le_add_of_nonneg_right hs)

theorem eb_decomp_identity (a th mu ths : Int) :
    a * th + (1 - a) * mu - ths = a * (th - ths) + (1 - a) * (mu - ths) := by
  have hl1 : (1 - a) * mu = mu + -(a * mu) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.one_mul, Int.neg_mul]
  have hl2 : (1 - a) * (mu - ths) = (mu + -(a * mu)) + (-ths + a * ths) := by
    rw [Int.sub_eq_add_neg, Int.add_mul 1 (-a) (mu - ths), Int.one_mul, Int.neg_mul a (mu - ths)]
    rw [Int.sub_eq_add_neg, Int.mul_add a mu (-ths), Int.mul_neg a ths, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hl1, hl2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add a th (-ths), Int.mul_neg a ths]
  have ha : -(a * ths) + a * ths = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have hrhs :
      (a * th + -(a * ths)) + ((mu + -(a * mu)) + (-ths + a * ths)) =
      (a * th + (mu + -(a * mu)) + -ths) + (-(a * ths) + a * ths) := by
    ac_rfl
  rw [hrhs, ha, Int.add_zero]

theorem teacher_excess_nonneg (base exc : Int) (he : 0 <= exc) :
    base <= base + exc :=
  Int.le_add_of_nonneg_right he

theorem scale_invariance_mult (a g b : Int) :
    a * g - a * b = a * (g - b) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]

theorem ridge_reg_positive (h lam : Int) (hh : 0 <= h) (hl : 0 < lam) :
    0 < h + lam :=
  Int.lt_of_lt_of_le hl (Int.le_add_of_nonneg_left hh)

theorem trapezoidal_midpoint_weights (f0 f1 : Int) :
    f0 + f1 = f1 + f0 :=
  Int.add_comm f0 f1

theorem weak_test_func_count (r : Nat) :
    0 < r + 1 :=
  Nat.succ_pos r

theorem ood_convex_hull_bracket (lo x hi : Int) (h1 : lo <= x) (h2 : x <= hi) :
    lo <= hi :=
  Int.le_trans h1 h2

theorem quadrature_residual_sq_nonneg (e : Int) :
    0 <= e * e := by
  match Int.le_total 0 e with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem normalize_denom_pos (n eps : Int) (hn : 0 <= n) (he : 0 < eps) :
    0 < n + eps :=
  Int.lt_of_lt_of_le he (Int.le_add_of_nonneg_left hn)

theorem pde_operator_count (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

theorem snr_monotone_numerator (q1 q2 : Int) (h : q1 <= q2) :
    1 + q1 <= 1 + q2 :=
  Int.add_le_add_left h 1

theorem eb_weight_complement_pos (tau sigma : Int) (hs : 0 <= sigma) :
    tau <= tau + sigma :=
  Int.le_add_of_nonneg_right hs

theorem normal_eq_residual_zero (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem spectral_frequency_count (m : Nat) :
    m < m + 1 :=
  Nat.lt_succ_self m

theorem dt_half_step_pos (dt : Int) (h : 0 < dt) :
    0 < dt + 0 := by
  rw [Int.add_zero]
  exact h

theorem label_free_teacher_gap (lt ls : Int) (h : lt <= ls) :
    0 <= ls - lt :=
  Int.sub_nonneg_of_le h

theorem ridge_trace_add_nonneg (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

end WeldWeakFormDistillation
