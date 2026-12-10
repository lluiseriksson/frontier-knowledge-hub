namespace SnbridgeOffpolicyLlm

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem logit_update_zero_sum (a0 a1 a2 : Int) (h : a0 + a1 + a2 = 1) :
    (1 - a0) + (-a1) + (-a2) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : 1 + -a0 + -a1 + -a2 = 1 + -(a0 + a1 + a2) := by
    simp only [Int.neg_add]
    ac_rfl
  rw [g, h, Int.add_right_neg]

theorem four_alpha_one_sub_alpha_le_one (a : Int) (s : Int) (h : s = 1) :
    4 * a * (s - a) <= s * s := by
  have hsq : 0 <= (s - 2 * a) * (s - 2 * a) := sq_nonneg (s - 2 * a)
  rw [h]
  rw [h] at hsq
  have hid : 1 * 1 - 4 * a * (1 - a) = (1 - 2 * a) * (1 - 2 * a) := by
    have hlhs : 1 * 1 - 4 * a * (1 - a) = 1 + -(2 * a) + -(2 * a) + (2 * a) * (2 * a) := by
      have h4 : (4 : Int) * a = 2 * a + 2 * a := by
        have ht : (4 : Int) = 2 + 2 := rfl
        rw [ht, Int.add_mul]
      rw [Int.one_mul, h4, Int.add_mul, Int.mul_sub, Int.mul_one]
      have hpair : (2 * a) * a + (2 * a) * a = (2 * a) * (2 * a) := by
        rw [<- Int.mul_add, <- Int.two_mul a]
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have g : 1 + (-(2 * a) + (2 * a) * a + (-(2 * a) + (2 * a) * a)) =
          1 + -(2 * a) + -(2 * a) + ((2 * a) * a + (2 * a) * a) := by ac_rfl
      rw [g, hpair]
    have hrhs : (1 - 2 * a) * (1 - 2 * a) = 1 + -(2 * a) + -(2 * a) + (2 * a) * (2 * a) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
      ac_rfl
    rw [hlhs, hrhs]
  rw [<- hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem bridge_simplex_sum (m1 m2 : Int) (h : m1 + m2 = 1) :
    1 - m1 = m2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem variance_reduction_cm_pos (m : Nat) (_hm : 1 <= m) :
    0 < (m + 1) * (m + 1) :=
  Nat.mul_pos (Nat.zero_lt_succ m) (Nat.zero_lt_succ m)

theorem importance_weight_nonneg (w q : Int) (hw : 0 <= w) (hq : 0 <= q) :
    0 <= w * q :=
  Int.mul_nonneg hw hq

theorem shadow_draw_count_pos (m : Nat) (hm : 1 <= m) :
    0 < m :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hm

theorem pairwise_advantage_antisym (a0 ak : Int) :
    (a0 - ak) + (ak - a0) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : a0 + -ak + (ak + -a0) = (a0 + -a0) + (-ak + ak) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem softmax_shift_invariant_diff (z0 zk c : Int) :
    (z0 + c) - (zk + c) = z0 - zk := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have g : z0 + c + (-zk + -c) = z0 + -zk + (c + -c) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem gamma_interpolation_complement (g : Int) (hg : g <= 1) :
    0 <= 1 - g :=
  Int.sub_nonneg_of_le hg

theorem token_vocab_size_pos (v : Nat) : 0 < v + 1 := Nat.zero_lt_succ v

theorem l1_norm_pair_bound (a0 : Int) (h0 : 0 <= a0) (h1 : a0 <= 1) :
    0 <= a0 * (1 - a0) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem partition_scale_cancellation (k : Int) (hk : 0 < k) :
    0 <= k :=
  Int.le_of_lt hk

theorem exchangeable_draw_sym (x0 xk : Int) :
    x0 + xk = xk + x0 :=
  Int.add_comm x0 xk

theorem reinforce_tug_zero (d : Int) : d - d = 0 := Int.sub_self d

theorem baseline_conservation_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_advantage_zero_step (a : Int) (ha : a = 0) :
    a * 2 = 0 := by
  rw [ha, Int.zero_mul]

theorem clipped_is_weight_gap (w1 w2 : Int) (h : w1 <= w2) :
    0 <= w2 - w1 :=
  Int.sub_nonneg_of_le h

theorem sample_pool_increment (m : Nat) : m < m + 1 := Nat.lt_succ_self m

theorem master_equation_scale (z : Int) (hz : z = 1) :
    z * 1 = 1 := by
  rw [hz, Int.mul_one]

theorem shadow_sample_sum_assoc (m1 m2 m3 : Nat) :
    (m1 + m2) + m3 = m1 + (m2 + m3) :=
  Nat.add_assoc m1 m2 m3

end SnbridgeOffpolicyLlm
