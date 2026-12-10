namespace StarsRlStrategySwitch

theorem convex_update_sum_weights (a : Int) :
    (1 - a) + a = 1 :=
  Int.sub_add_cancel 1 a

theorem rw_prediction_error_zero (q r : Int) (h : q = r) :
    r - q = 0 := by
  rw [h, Int.sub_self]

theorem convex_hull_lower_bound (z a b m : Int)
    (hz : 0 <= z) (hz1 : z <= 1) (ha : m <= a) (hb : m <= b) :
    m * 1 <= z * a + (1 - z) * b := by
  have hz_comp : 0 <= 1 - z := Int.sub_nonneg_of_le hz1
  have h1 : z * m <= z * a := Int.mul_le_mul_of_nonneg_left ha hz
  have h2 : (1 - z) * m <= (1 - z) * b := Int.mul_le_mul_of_nonneg_left hb hz_comp
  have hsum := Int.add_le_add h1 h2
  have hfac : z * m + (1 - z) * m = (z + (1 - z)) * m := by rw [Int.add_mul]
  rw [hfac, Int.add_comm z (1 - z), Int.sub_add_cancel, Int.one_mul] at hsum
  rw [Int.mul_one]
  exact hsum

theorem generalization_weight_sum_invariant (d0 d1 z : Int) :
    (z * d0 + (1 - z) * d1) + (z * d1 + (1 - z) * d0) = d0 + d1 := by
  have g1 : z * d0 + (1 - z) * d1 + (z * d1 + (1 - z) * d0) =
      (z * d0 + (1 - z) * d0) + (z * d1 + (1 - z) * d1) := by ac_rfl
  rw [g1, <- Int.add_mul, <- Int.add_mul, Int.add_comm z (1 - z), Int.sub_add_cancel, Int.one_mul, Int.one_mul]

theorem learning_rate_complement_nonneg (a : Int) (ha : a <= 1) :
    0 <= 1 - a :=
  Int.sub_nonneg_of_le ha

theorem reward_prediction_sign_pos (q r : Int) (h : q < r) :
    0 < r - q :=
  Int.sub_pos_of_lt h

theorem loss_aversion_penalty_nonneg (lam : Int) (hl : 0 <= lam) :
    -lam <= 0 :=
  Int.neg_nonpos_of_nonneg hl

theorem strategy_count_positive (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem forgetting_decay_monotone (p q : Int) (hp : 0 <= p) (hq : 0 <= q) :
    0 <= p * q :=
  Int.mul_nonneg hp hq

theorem perseveration_trace_positive (one_sub_xi k : Int) (hk : 0 <= k) (hx : 0 <= one_sub_xi) :
    0 < 1 + one_sub_xi * k :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right (Int.mul_nonneg hx hk))

theorem deck_choice_partition (a b tot : Nat) (h : a + b = tot) :
    tot - a = b := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem prt_response_bias_shift (g r : Int) :
    g + r - r = g :=
  Int.add_sub_cancel g r

theorem state_binary_symmetry : (1 : Nat) + 1 = 2 := rfl

theorem softmax_shift_diff_invariant (q1 q2 c : Int) :
    (q1 + c) - (q2 + c) = q1 - q2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have g : q1 + c + (-q2 + -c) = q1 + -q2 + (c + -c) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem trial_horizon_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem unchosen_value_decay_zero : (0 : Int) * 0 = 0 := rfl

theorem dual_model_parameter_sum (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem zero_alpha_static_q (q r : Int) :
    q + 0 * (r - q) = q := by
  rw [Int.zero_mul, Int.add_zero]

theorem latent_state_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem history_weight_nonneg (h : Int) (hh : 0 <= h) :
    0 <= 2 * h :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hh

end StarsRlStrategySwitch
