namespace CompIndistinguishableLearn

theorem sd_triangle_inequality (a b c d1 d2 : Int)
    (h1 : a - b <= d1) (h2 : b - c <= d2) :
    a - c <= d1 + d2 := by
  have hs : (a - b) + (b - c) <= d1 + d2 := Int.add_le_add h1 h2
  have hb : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (a - b) + (b - c) = a - c := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-b) b (-c), Int.add_comm (-b) b, hb, Int.zero_add]
  rw [heq] at hs
  exact hs

theorem sd_to_pac_accuracy (one sd inv_a : Int)
    (h : sd <= inv_a) :
    one - inv_a <= one - sd :=
  Int.sub_le_sub_left h one

theorem advantage_nonneg (p q : Int) (h : q <= p) :
    0 <= p - q :=
  Int.sub_nonneg_of_le h

theorem scheffe_set_domination (ps qs : Int) (h : qs <= ps) :
    0 <= ps - qs :=
  Int.sub_nonneg_of_le h

theorem total_prob_complement (p_good p_err den : Int) (h : p_good + p_err = den) :
    den - p_err = p_good := by
  rw [← h, Int.add_sub_cancel]

theorem dist_learning_sample_add (s : Nat) :
    s < s + 1 :=
  Nat.lt_succ_self s

theorem statistical_distance_unit_bound (sd den : Int) (h : sd <= den) :
    0 <= den - sd :=
  Int.sub_nonneg_of_le h

theorem distinguisher_advantage_monotone (a1 a2 b : Int) (h : a1 <= a2) (hb : 0 <= b) :
    a1 * b <= a2 * b :=
  Int.mul_le_mul_of_nonneg_right h hb

theorem hybrid_chain_two_steps (sd1 sd2 : Int) (h1 : 0 <= sd1) (h2 : 0 <= sd2) :
    0 <= sd1 + sd2 :=
  Int.add_nonneg h1 h2

theorem ci_distribution_sample_pos (s : Nat) :
    0 < s + 1 :=
  Nat.succ_pos s

theorem pac_error_slack (err eps : Int) (h : err <= eps) :
    0 <= eps - err :=
  Int.sub_nonneg_of_le h

theorem inverse_alpha_monotone (a1 a2 : Int) (h : a1 <= a2) :
    0 <= a2 - a1 :=
  Int.sub_nonneg_of_le h

theorem total_variation_symm_zero (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem oracle_query_budget (q1 q2 : Nat) :
    q1 + q2 = q2 + q1 :=
  Nat.add_comm q1 q2

theorem one_way_func_security_slack (adv negl : Int) (h : adv <= negl) :
    adv <= negl + 0 := by
  rw [Int.add_zero]
  exact h

theorem probability_partition_two (p1 p2 s : Int)
    (hp2 : 0 <= p2) (h : p1 + p2 = s) :
    p1 <= s := by
  have hle : p1 <= p1 + p2 := Int.le_add_of_nonneg_right hp2
  rw [h] at hle
  exact hle

theorem sample_complexity_poly (n1 n2 : Nat) (h1 : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h1 (Nat.le_succ n2)

theorem distribution_oracle_step (s1 s2 : Nat) :
    s1 + (s2 + 1) = (s1 + s2) + 1 :=
  (Nat.add_assoc s1 s2 1).symm

theorem szk_oracle_advantage_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem si_pac_equiv_reflexive (x : Int) :
    x + 0 = x :=
  Int.add_zero x

end CompIndistinguishableLearn
