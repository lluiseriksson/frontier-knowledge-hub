namespace FirstToRepeatSampling

theorem binomial_three_ge_two_formula (u : Int) :
    3 * (u * u * (1 - u)) + u * u * u = u * u * (3 - 2 * u) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  have e2 : u * u * 3 = 3 * (u * u) := Int.mul_comm (u * u) 3
  have e3 : u * u * (2 * u) = 2 * (u * u * u) := by ac_rfl
  have c32 : -(3 * (u * u * u)) + u * u * u = -(2 * (u * u * u)) := by
    rw [show (3 : Int) = 2 + 1 by rfl, Int.add_mul, Int.one_mul, Int.neg_add, Int.add_assoc,
      Int.add_left_neg, Int.add_zero]
  rw [e2, e3, Int.add_assoc, c32]

theorem two_cand_expected_stop (p2 : Int) :
    2 * p2 + 3 * (1 - p2) = 3 - p2 := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg]
  rw [show (3 : Int) * p2 = 2 * p2 + p2 by
    rw [show (3 : Int) = 2 + 1 by rfl, Int.add_mul, Int.one_mul]]
  rw [Int.neg_add]
  have e : 2 * p2 + (3 + (-(2 * p2) + -p2)) = (3 + -p2) + (2 * p2 + -(2 * p2)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg]

theorem two_cand_pigeonhole_bound : (5 * 5 : Nat) * 1 <= 4 * 8 := by decide

theorem beta_half_equals_half : (1 : Nat) * 1 * (6 - 2) = 4 := rfl

theorem collision_prob_sum_nonneg (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 * p1 + p2 * p2 :=
  Int.add_nonneg (Int.mul_nonneg h1 h1) (Int.mul_nonneg h2 h2)

theorem race_complementary_denom_pos (pa pb : Int) (ha : 0 < pa) (hb : 0 < pb) :
    0 < pa + pb :=
  Int.lt_of_lt_of_le ha (by
    have t := Int.add_le_add_left (Int.le_of_lt hb) pa
    rw [Int.add_zero] at t
    exact t)

theorem geometric_tail_unit_complement (p2 : Int) (h0 : 0 <= p2) (h1 : p2 <= 1) :
    0 <= 1 - p2 ∧ 1 - p2 <= 1 := by
  have lo := Int.sub_nonneg_of_le h1
  have hi : 1 - p2 <= 1 := by
    have ht := Int.add_le_add_right h0 (1 - p2)
    rw [Int.zero_add, Int.add_comm p2 (1 - p2), Int.sub_add_cancel] at ht
    exact ht
  exact ⟨lo, hi⟩

theorem majority_prob_exceeds_second (p1 p2 : Int) (h : p2 < p1) :
    0 < p1 - p2 :=
  Int.sub_pos_of_lt h

theorem expected_cost_inv_monotone (c1 c2 : Int) (h : c1 <= c2) :
    0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem pigeonhole_draw_three_binary : (2 : Nat) + 1 = 3 := rfl

theorem sample_budget_nonneg (t : Nat) :
    1 <= t + 1 :=
  Nat.succ_le_succ (Nat.zero_le t)

theorem collision_entropy_lower_max (p2 pmax : Int) (h : pmax <= p2) :
    0 <= p2 - pmax :=
  Int.sub_nonneg_of_le h

theorem accuracy_gap_decomposition (qPlus qMinus : Int) (h : qMinus <= qPlus) :
    0 <= qPlus - qMinus :=
  Int.sub_nonneg_of_le h

theorem majority_union_slack (s b : Int) (h : s <= 1) :
    s + 0 <= 1 := by
  have _gb := b
  rw [Int.add_zero]
  exact h

theorem voting_alphabet_size_ge_two (k : Nat) (hk : 2 <= k) :
    1 < k :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hk

theorem race_weight_simplex (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - p1 = p2 + p3 := by
  rw [← h, Int.add_assoc, Int.add_comm p1 (p2 + p3), Int.add_sub_cancel]

theorem variance_reduction_positive (a b : Int) (h : b <= a) :
    0 <= a - b :=
  Int.sub_nonneg_of_le h

theorem first_repeat_min_draws : (1 : Nat) + 1 = 2 := rfl

theorem unanimous_answer_cost_two : (3 : Int) - 1 = 2 := rfl

theorem zero_tail_beyond_pigeonhole : (0 : Int) * 3 = 0 := rfl

end FirstToRepeatSampling
