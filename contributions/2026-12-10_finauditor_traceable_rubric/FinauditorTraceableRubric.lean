namespace FinauditorTraceableRubric

theorem rubric_min_score_zero_rating :
    10 * 1 + 6 * 0 = 10 := rfl

theorem rubric_max_score_ten_rating :
    10 * 1 + 6 * 10 = 70 := rfl

theorem rubric_monotone (r1 r2 : Int) (h : r1 <= r2) :
    10 + 6 * r1 <= 10 + 6 * r2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.le.intro 6 rfl)) 10

theorem rubric_bracket_bounds (r : Int) (h0 : 0 <= r) (_h10 : r <= 10) :
    10 <= 10 + 6 * r :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 6 rfl) h0)

theorem rubric_upper_cap (r : Int) (h10 : r <= 10) :
    10 + 6 * r <= 70 := by
  have h1 : 6 * r <= 6 * 10 := Int.mul_le_mul_of_nonneg_left h10 (Int.le.intro 6 rfl)
  exact Int.add_le_add_left h1 10

theorem overall_five_dimensions : (1 : Nat) + 1 + 1 + 1 + 1 = 5 := rfl

theorem accuracy_count_le_total (hits tot : Nat) (h : hits <= tot) :
    0 <= tot - hits := by
  have _h := h
  exact Nat.zero_le (tot - hits)

theorem return_numerator_shift (pt pprev : Int) :
    (pt - pprev) + pprev = pt :=
  Int.sub_add_cancel pt pprev

theorem flat_price_zero_return (p : Int) : p - p = 0 := Int.sub_self p

theorem positive_price_gain (p0 p1 : Int) (h : p0 < p1) :
    0 < p1 - p0 :=
  Int.sub_pos_of_lt h

theorem report_dimension_count_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem score_gap_nonneg (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 :=
  Int.sub_nonneg_of_le h

theorem sample_evidence_partition (m n : Nat) (h : m <= n) :
    (n - m) + m = n :=
  Nat.sub_add_cancel h

theorem traceable_node_count_pos (t : Nat) (ht : 1 <= t) :
    0 < t :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) ht

theorem rubric_mean_sum_comm (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem evaluation_batch_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_evidence_accuracy : (0 : Int) * 1 = 0 := rfl

theorem audit_step_increment (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem credibility_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= 5 * w :=
  Int.mul_nonneg (Int.le.intro 5 rfl) hw

theorem decision_label_binary : (0 : Nat) + 1 = 1 := rfl

end FinauditorTraceableRubric
