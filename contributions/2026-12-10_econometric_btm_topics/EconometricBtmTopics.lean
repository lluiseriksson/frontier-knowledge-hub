namespace EconometricBtmTopics

theorem distinct_pair_identity (p1 p2 p3 : Int) :
    (p1 + p2 + p3) * (p1 + p2 + p3) - (p1 * p1 + p2 * p2 + p3 * p3) =
    2 * (p1 * p2 + p1 * p3 + p2 * p3) := by
  simp only [Int.add_mul, Int.mul_add, Int.two_mul]
  have c21 : p2 * p1 = p1 * p2 := Int.mul_comm p2 p1
  have c31 : p3 * p1 = p1 * p3 := Int.mul_comm p3 p1
  have c32 : p3 * p2 = p2 * p3 := Int.mul_comm p3 p2
  rw [c21, c31, c32]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have g :
      (p1 * p1 + p1 * p2 + p1 * p3 + (p1 * p2 + p2 * p2 + p2 * p3) + (p1 * p3 + p2 * p3 + p3 * p3)) +
      (-(p1 * p1) + -(p2 * p2) + -(p3 * p3)) =
      ((p1 * p1 + -(p1 * p1)) + (p2 * p2 + -(p2 * p2)) + (p3 * p3 + -(p3 * p3))) +
      ((p1 * p2 + p1 * p3 + p2 * p3) + (p1 * p2 + p1 * p3 + p2 * p3)) := by
    ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.zero_add]
  ac_rfl

theorem btm_kernel_symmetric (th pu pv : Int) :
    th * pu * pv = th * pv * pu := by
  ac_rfl

theorem pooled_topic_sum_one (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem self_overlap_below_one (psi : Int) (h : psi < 1) :
    0 < 1 - psi :=
  Int.sub_pos_of_lt h

theorem topic_proportion_nonneg (w t : Int) (hw : 0 <= w) (ht : 0 <= t) :
    0 <= w * t :=
  Int.mul_nonneg hw ht

theorem document_count_positive (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

theorem topic_count_k_positive (k : Nat) (hk : 1 <= k) :
    0 < k :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem biterm_pair_cardinality (m : Nat) (hm : 2 <= m) :
    0 < m - 1 :=
  Nat.sub_pos_of_lt hm

theorem simplex_entry_le_one (t : Int) (h : t <= 1) :
    0 <= 1 - t :=
  Int.sub_nonneg_of_le h

theorem conditional_posterior_nonneg (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 :=
  Int.add_nonneg h1 h2

theorem corpus_weight_unit (w : Int) (hw : w = 1) :
    w * 1 = 1 := by
  rw [hw, Int.mul_one]

theorem biterm_order_comm (u v : Nat) :
    u + v = v + u :=
  Nat.add_comm u v

theorem empirical_prevalence_gap (t1 t2 : Int) (h : t1 <= t2) :
    0 <= t2 - t1 :=
  Int.sub_nonneg_of_le h

theorem econometric_paper_partition (n1 n2 tot : Nat) (h : n1 + n2 = tot) :
    tot - n1 = n2 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem word_distribution_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_topic_weight_zero (p : Int) : 0 * p = 0 := Int.zero_mul p

theorem mixture_likelihood_pos (t p : Int) (ht : 0 < t) (hp : 0 < p) :
    0 < t * p :=
  Int.mul_pos ht hp

theorem distinct_words_count : (1 : Nat) + 1 = 2 := rfl

theorem sample_biterm_step (s : Nat) : s < s + 1 := Nat.lt_succ_self s

theorem posterior_zero_diff (q : Int) : q - q = 0 := Int.sub_self q

end EconometricBtmTopics
